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
- No marca como `resolved` una consulta con una parte sin respaldo: si alguna parte requiere revisión, se deriva el conjunto. El motivo de la derivación informa igualmente lo que sí se puede responder.
- No usa recuperación por fragmentos (RAG) ni otras fuentes además de la base documental.
- No procesa consultas en paralelo ni expone una interfaz para usuarios finales.
- Trabaja solo con datos sintéticos y en local.

## Recorrido de una consulta

Una consulta entra como un archivo de `inbox/`, recorre Python, n8n y Gemini, y vuelve a Python, que valida el resultado y lo guarda en `data/state.json`.

Véase anexo_1.svg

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
| Python (`centro_horizonte/processor.py`) | Lee `inbox/`, carga y guarda `state.json`, decide qué consultas enviar, llama al Webhook con `call_n8n`, valida el contrato, registra los errores técnicos | Decidir si una consulta se resuelve o se deriva; leer la base documental |
| n8n (`n8n/workflow.json`) | Recibe `{id, question}`, lee la base documental, invoca a Gemini, normaliza el resultado y lo devuelve por HTTP | Escribir archivos; guardar estado |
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

Si alguna parte requiere revisión, la consulta queda en `needs_review`. Aun así, el mensaje que recibe la persona no se limita a avisar que se deriva: informa lo que sí se puede responder con la documentación e indica qué se deriva y por qué.

El contrato exige `answer = null` cuando el estado es `needs_review`, así que ese contenido va en `reason`. Gemini lo redacta con tres partes, en este orden:

1. Lo que sí se puede informar, con hechos de la base. Se omite si no hay nada respondible.
2. Qué parte se deriva a revisión humana.
3. El motivo de la derivación.

`sources` incluye las fuentes que respaldan la parte informada y las que justifican la derivación. Cuando la consulta tiene una sola parte y requiere revisión, `reason` contiene solo la derivación y su motivo.

Ejemplo ilustrativo del contenido de `reason` para `consulta_009`:

```text
Con 17 años podés inscribirte: el requisito es tener al menos 16 años.
Derivamos a revisión humana la consulta sobre cursos presenciales en enero de 2027.
Motivo: la documentación no publica información sobre cursos presenciales ni fechas de inicio para ese mes.
```

- Alternativa considerada: agregar un campo propio (por ejemplo `partial_answer`) o completar `answer` cuando el estado es `needs_review`. La descartamos porque la especificación fija seis propiedades y pide `answer = null` en `needs_review`, por lo que Python rechazaría la respuesta. Si el equipo prefiere cambiar el contrato, hay que acordarlo antes con el mentor.
- Consecuencia para las pruebas: además del estado, se verifica que los hechos incluidos en `reason` estén respaldados por la base y que la parte derivada se nombre de forma explícita.

Lo que se espera para las consultas públicas con este caso. Los resultados definitivos van en `docs/pruebas.md`, antes de ejecutar.

| Consulta | Se informa en `reason` | Se deriva y por qué | Estado esperado |
|---|---|---|---|
| `consulta_009` | Con 17 años se puede inscribir: el mínimo es 16 | Cursos presenciales en enero de 2027: no hay información ni fechas publicadas | `needs_review` |
| `consulta_010` | La inscripción es por formulario electrónico, con 16 años mínimos y un correo, y se confirma por correo | Pago en cuotas: no hay información publicada | `needs_review` |
| `consulta_011` | Nada respondible | Cursos presenciales en enero de 2027: sin información publicada, lo que no confirma que no vayan a existir | `needs_review` |
| `consulta_012` | Las duraciones de los tres cursos: ocho, seis y cuatro semanas | La consulta es ambigua: se pide aclarar a qué curso se refiere | `needs_review` |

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
