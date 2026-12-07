# Diseño de la solución

## Problema y alcance

El Centro Horizonte recibe consultas de personas interesadas en sus talleres. Cada consulta debe responderse solo con lo que dice la documentación institucional (`knowledge/knowledge_base.md`) o, si la documentación no alcanza, marcarse para que la revise una persona. El prototipo automatiza ese circuito con tres piezas: un procesador en Python que gestiona los archivos y el estado, un workflow de n8n que expone un Webhook y Gemini, que redacta la respuesta o decide la derivación.

Qué cubre:

- Lee las consultas de `inbox/*.txt`, una por archivo. El nombre del archivo sin extensión es el identificador.
- Responde con hechos explícitos de las cinco fuentes de la base (`institucion`, `cursos`, `inscripciones`, `calendario`, `certificaciones`) y las cita.
- Clasifica cada consulta en una de las siete categorías de la especificación.
- Deriva a revisión humana lo que no puede responder con evidencia.
- Conserva el resultado de cada consulta en un archivo de estado, de modo que una nueva ejecución no repita trabajo ya hecho.

Qué no cubre:

- No contacta a ninguna persona. `needs_review` es una marca en el estado, no una notificación.
- No responde parcialmente: si una parte de la consulta requiere revisión, se deriva el conjunto.
- No usa recuperación por fragmentos (RAG) ni otras fuentes además de la base documental.
- No procesa consultas en paralelo ni expone una interfaz para usuarios finales.
- Trabaja solo con datos sintéticos y en local.

## Recorrido de una consulta

Una consulta entra como un archivo de `inbox/`, recorre Python, n8n y Gemini, y vuelve a Python, que valida el resultado y lo guarda en `data/state.json`.

```mermaid
flowchart TD
  A["Cargar config y state.json"] --> B{"state.json corrupto?"}
  B -- Sí --> X(["Error visible y corte"])
  B -- No --> C["Listar inbox/*.txt<br/>id = nombre sin extensión"]
  C --> D{"Quedan consultas?"}
  D -- No --> Z(["Resumen final"])
  D -- Sí --> E{"Ya resolved o needs_review?"}
  E -- Sí, saltar --> D
  E -- No: nueva o error --> F["call_n8n con id y question"]
  F --> G{"Falla técnica?<br/>timeout, HTTP o JSON"}
  G -- Sí --> H["status = error + motivo"]
  G -- No --> I{"Contrato válido?<br/>6 campos"}
  I -- No --> H
  I -- Sí --> J["Usar respuesta de n8n"]
  H --> K[("state.json<br/>escritura atómica")]
  J --> K
  K --> D
```

Dentro de la llamada `call_n8n`, el workflow hace lo siguiente:

```mermaid
flowchart LR
  W["Webhook POST /webhook/consultas"] --> R["Leer knowledge_base.md"]
  R --> G["Gemini: una llamada con salida estructurada"]
  G --> V["Code: normalizar"]
  V --> O["Respond to Webhook: JSON de 6 campos"]
```

### Responsabilidades

| Componente | Hace | No hace |
|---|---|---|
| Python (`processor.py`) | Lee `inbox/`, carga y guarda `state.json`, decide qué consultas enviar, llama al Webhook con `call_n8n`, valida el contrato, registra los errores técnicos | Decidir si una consulta se resuelve o se deriva; leer la base documental |
| n8n (`workflow.json`) | Recibe `{id, question}`, lee la base documental, invoca a Gemini, normaliza el resultado y lo devuelve por HTTP | Escribir archivos; guardar estado |
| Gemini | Elige la categoría principal, decide `resolved` o `needs_review`, redacta `answer` o `reason` y lista las fuentes usadas | Inventar datos que no estén en la base |

### Estados

| Estado | Quién lo asigna | Qué pasa en la siguiente ejecución |
|---|---|---|
| `resolved` | Gemini, validado por Python | No se reenvía |
| `needs_review` | Gemini, validado por Python | No se reenvía |
| `error` | Python | Se reintenta una vez por ejecución, sin ciclo de reintentos |

`error` no es una decisión funcional del modelo. Python lo asigna ante un timeout, un código HTTP distinto de 200, un JSON inválido o una respuesta que no cumple el contrato. El registro conserva el identificador y un motivo, y no pisa resultados anteriores de otras consultas.

## Decisiones

### Estado y persistencia

Usamos un único `data/state.json`, un diccionario indexado por identificador. Se escribe después de cada consulta, en un archivo temporal que luego se renombra, para no dejar un estado a medias si el programa se corta. Si el archivo existe pero no se puede leer como JSON, el programa se detiene con un error visible y no lo sobrescribe.

- Alternativa considerada: SQLite para el estado más un JSON aparte con las respuestas finales. La descartamos porque la especificación pide un diccionario persistido como JSON, porque duplicaba la información en dos lugares y porque agregaba una dependencia sin resolver un problema real con doce consultas.
- Si hace falta un reporte legible para las pruebas, se genera a partir de `state.json` y no forma parte del flujo.

### Clasificación y decisión

Una sola llamada a Gemini devuelve a la vez `category`, `status`, `answer`, `reason` y `sources`. En n8n usamos un Basic LLM Chain con un parser de salida estructurada.

- Alternativa considerada: dos pasos, primero una verificación de si la consulta está vinculada a la base y después la redacción. La descartamos porque duplica las llamadas y deja que las dos decisiones se contradigan; además, la regla de derivación depende del contenido de la respuesta y conviene que se tome junto con ella.
- Alternativa considerada: nodo AI Agent. La descartamos porque no hay herramientas que invocar y complica la explicación y la depuración.
- La categoría es el tema principal. En consultas con varios temas, el prompt le pide a Gemini que atienda todas las partes y elija la categoría del tema dominante.

### Fundamentación

El workflow lee `knowledge_base.md` completo y lo incluye en el prompt. Son cinco secciones cortas, por lo que no necesitamos dividir ni recuperar fragmentos.

- Una respuesta `resolved` debe citar al menos una fuente que respalde cada afirmación. Python rechaza fuentes fuera de las cinco válidas o repetidas.
- En `needs_review`, `sources` lista las fuentes que justifican la derivación y puede quedar vacía si la consulta no se relaciona con la base.
- Una negación explícita de la documentación sobre un tema dentro del alcance puede resolver la pregunta. Que algo no esté publicado no confirma que no vaya a existir: si se pregunta por esa disponibilidad futura, se deriva.

### Consultas con varias partes

Si alguna parte requiere revisión, se deriva toda la consulta y `reason` explica cuál. Entre las consultas públicas, esto condiciona los casos siguientes. Los resultados esperados definitivos van en `docs/pruebas.md`, antes de ejecutar.

| Consulta | Qué la hace interesante |
|---|---|
| `consulta_009` | La edad es resoluble (hay que tener al menos 16 años), pero la disponibilidad de cursos presenciales en enero de 2027 no está publicada: se espera `needs_review` |
| `consulta_010` | La inscripción es resoluble, pero la base no publica información sobre cuotas: se espera `needs_review` |
| `consulta_011` | Pregunta por actividad futura sin información publicada: se espera `needs_review` |
| `consulta_012` | "El curso" es ambiguo porque hay tres con duraciones distintas: se espera `needs_review` |

### Errores

- Los fallos técnicos los registra Python con estado `error`. El modelo nunca devuelve ese estado.
- Python valida las seis propiedades de la respuesta: `id` igual al enviado, `category` y `status` dentro de los valores permitidos, `answer` no vacío solo si es `resolved`, `reason` no vacío solo si es `needs_review`, y `sources` sin duplicados y válidas. Una respuesta que no cumple se registra como `error`.
- La validación está en dos capas con funciones distintas: el nodo Code de n8n normaliza (por ejemplo, elimina fuentes repetidas) y Python es la última barrera antes de guardar.
- Los tiempos de espera están ordenados: n8n corta la ejecución a los 60 s y el cliente espera hasta 90 s, de modo que Python ve el fallo y no se queda colgado.
- No hay ciclo de reintentos: las consultas en `error` se reintentan en la ejecución siguiente.

## Organización del trabajo

Integrantes, responsabilidades y forma de revisión entre integrantes: pendientes de definir por el equipo.

Mientras tanto, el trabajo avanza por iteraciones pequeñas, cada una con su commit y su entrada en `docs/bitacoraIA.md`, según `AGENTS.md`. El orden previsto, sujeto a ajuste, es:

1. Cliente y gestión del estado en Python.
2. Workflow mínimo en n8n con Gemini.
3. Validación del contrato.
4. Manejo de errores y reintentos.
5. Pruebas: doce casos públicos, tres adicionales y comparación antes y después de una mejora.
