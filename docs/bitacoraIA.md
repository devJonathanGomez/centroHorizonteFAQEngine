# Bitácora de IA

## 2026-12-07 · Reglas de trabajo para la entrega

### Pedido original

El usuario incluyó la consigna del proyecto como contexto y pidió lo siguiente.

> quiero que crees un AGENTS.md, ten en cuenta que esta actividad es la entrega final de un certificado en ia, no simplemente generes codigo y crees la aplicacion completa, ve generando porciones pequeñas de codigo y explicandola (no seas demasiado extenso con las explicaciones) agrega al AGENTS.md la creacion de un commit por iteracion y agrega a un archivo llamado bitacoraIA.md el prompt con el que creas el commit y una explicacion completa de todos los cambios que realizaste, no puedes eliminar ni modificar lineas de este archivo, solo agregar al final

### Indicaciones posteriores

> crea este archivo dentro de la carpeta docs/

> no modifiques docs/bitacora.md a menos que se te indique explicitamente, confirma los cambios con el usuario antes de realizarlo

### Prompt de implementación

```text
PLEASE IMPLEMENT THIS PLAN:
# Crear `AGENTS.md` y `docs/bitacoraIA.md`

## Primera iteración

- Crear `AGENTS.md` en la raíz con las reglas de trabajo para la entrega del certificado de IA y referencias a la consigna, la especificación técnica y los criterios de evaluación.
- Crear `docs/bitacoraIA.md` con una primera entrada que registre el pedido original, las indicaciones posteriores y los cambios realizados. El primer commit abarcará estos dos archivos.

## Reglas para las siguientes iteraciones

- Completar un objetivo pequeño y comprobable por pedido. Explicar brevemente qué se hizo, cómo funciona y cómo se verificó, para que el equipo pueda revisar y defender cada decisión.
- Agregar al final de `docs/bitacoraIA.md` una entrada con la fecha, el prompt del usuario, el mensaje del commit, una explicación completa de los cambios y las verificaciones realizadas. Si el prompt contiene credenciales, omitirlas y dejar constancia de la omisión.
- Preservar todas las líneas de `docs/bitacoraIA.md`. Registrar cualquier corrección mediante una nueva entrada al final.
- **Editar `docs/bitacora.md` únicamente si el usuario lo pide de forma explícita.** En ese caso, presentar los cambios propuestos y esperar su confirmación antes de editar el archivo.
- Crear un commit local por iteración que incluya los cambios y su entrada en `docs/bitacoraIA.md`.

## Verificación

- Revisar que el primer commit incluya únicamente `AGENTS.md` y `docs/bitacoraIA.md`, que la entrada documente ambos cambios y que el contenido esté libre de secretos.
- Usar el mensaje `docs: definir el trabajo por iteraciones y el registro de IA` y verificar que el commit quede creado.
```

### Cambios realizados

- Se creó `AGENTS.md` para orientar el desarrollo del certificado. La guía vincula los documentos del starter, limita cada pedido a un objetivo comprobable y pide una explicación breve para facilitar la revisión y la defensa. Indica cómo preservar el historial de IA, qué debe contener cada entrada y cómo incluirla en el mismo commit que su cambio. Registra el requisito de pedido explícito, propuesta previa y confirmación para editar `docs/bitacora.md`.
- Se creó `docs/bitacoraIA.md` para registrar el aporte de IA desde la primera iteración. Esta entrada reúne el pedido original, sus ajustes, el prompt de implementación y el detalle del trabajo. Las entradas siguientes se agregarán al final.

### Mensaje del commit

`docs: definir el trabajo por iteraciones y el registro de IA`

### Verificaciones realizadas

- Se comprobó que los únicos archivos nuevos eran `AGENTS.md` y `docs/bitacoraIA.md` y que Git no mostraba cambios en archivos ya versionados.
- Se validaron la codificación UTF-8, los saltos de línea finales y los destinos de los enlaces. La revisión del contenido y la búsqueda de patrones habituales no detectaron credenciales.

## 2026-12-07 · Documento de diseño del flujo

### Pedido original

> tomando como referencia el excalidraw que generaste, produce el docs/diseño.md de diseño de flujo requerido en el proyecto. Lee las especificaciones necesarias yhacenos las consultas que creas pertinentes para optimizar el resultado

### Respuestas del usuario a las consultas previas

- Persistencia: un único `state.json`, sin SQLite ni archivo final aparte.
- Nodo de n8n: Basic LLM Chain con salida estructurada, no AI Agent.
- Archivo y commit: `docs/diseno.md`, con commit y entrada de bitácora.
- Organización del trabajo: dejar pendiente, porque el equipo aún no la definió.

### Cambios realizados

- Se creó `docs/diseno.md` a partir de `plantillas/diseno.md`, con sus cuatro secciones: problema y alcance, recorrido de una consulta, decisiones y organización del trabajo.
- Alcance: se declararon el circuito (inbox, n8n, Gemini, estado) y los límites (sin contacto humano real, sin respuestas parciales, sin RAG, solo datos sintéticos en local).
- Recorrido: dos diagramas Mermaid, uno para el procesador Python y otro para el subflujo de n8n, más tablas de responsabilidades por componente y de estados (`resolved`, `needs_review`, `error`) alineadas con `especificacion_tecnica.md`.
- Decisiones: estado en un único `data/state.json` con escritura atómica y alternativa SQLite descartada; una sola llamada a Gemini y alternativas descartadas (dos pasos, AI Agent); base documental completa en el prompt; tratamiento de consultas con varias partes, con las consultas 009 a 012 como casos que condicionan el diseño; manejo de errores con validación en dos capas y tiempos de espera ordenados (60 s en n8n, 90 s en el cliente).
- Organización del trabajo: se dejó pendiente la asignación de integrantes y la revisión cruzada, y se incluyó un orden previsto de iteraciones.
- No se versionó la carpeta `Claude outputs/`, que contiene el `.excalidraw` usado como borrador y no forma parte de este objetivo.

### Mensaje del commit

`docs: definir el diseño del flujo de consultas`

### Verificaciones realizadas

- Se contrastó el contenido con `especificacion_tecnica.md` (contrato de seis campos, estados, política de derivación, persistencia en JSON), `criterios_evaluacion.md` (evidencias de diseño y decisiones) y `compose.yaml` (timeout de ejecución de 60 s y acceso de solo lectura a la base).
- Se verificó contra `knowledge_base.md` y las consultas públicas que los casos 009 a 012 se describen según lo que la base publica. Los resultados esperados definitivos quedan para `docs/pruebas.md`.
- No se ejecutó código ni se renderizaron los diagramas Mermaid; queda pendiente comprobar su visualización en el repositorio remoto.
