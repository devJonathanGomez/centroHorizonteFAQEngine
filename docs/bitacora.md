# Bitácora del equipo

## Integrantes y acuerdos

- Integrantes: Diego Arce, Eliza Curbelo, Jonathan Gomez
- Responsabilidades iniciales: Jonathan, lectura, control de pendientes, creación del JSON y llamada a n8n (Python); Eliza, workflow en n8n; Diego, validación, errores y persistencia de la respuesta.
- Flujo de trabajo: `main` queda como rama de producción y el desarrollo se integra en `development`. Cada uno trabaja en ramas propias por desarrollo antes de subir a `development`.
- Revisión entre pares: a definir.

## Registro de trabajo

### 1 de diciembre de 2026

- **Fecha y participantes:** 1-dic. Diego Arce, Eliza Curbelo, Jonathan Gomez.
- **Propósito de la sesión:** organizarnos y arrancar el proyecto.
- **Cambios realizados y evidencia asociada:**
  - Creamos un primer repositorio con el zip que indicaba el portal del curso en ese momento y agregamos colaboradores.
  - Empezamos a esbozar un diseño preliminar del flujo de la aplicación.
- **Decisiones y motivos:** dedicarle full-time la semana del 7 al 11-dic, en la medida en que podamos liberar tiempo del trabajo y de otras responsabilidades.
- **Próximos pasos y responsables:** continuar el diseño del flujo en la siguiente instancia (equipo).

### 7 de diciembre de 2026

- **Fecha y participantes:** 7-dic. Diego Arce, Eliza Curbelo, Jonathan Gomez.
- **Propósito de la sesión:** rearmar el repositorio, acordar la forma de trabajo y bajar a un documento el diseño del flujo.
- **Cambios realizados y evidencia asociada:**
  - Creamos:
    - Un repositorio nuevo desde cero con los archivos del starter actualizado (commit `d90a345`). Configuramos colaboradores y cada uno lo clonó en su equipo.
    - La rama `development`.
    - `AGENTS.md`, `docs/bitacoraIA.md` y `docs/bitacora.md`, para que el agente del proyecto nos ayude a redactar decisiones y a avanzar con porciones chicas de código explicadas, teniendo siempre presentes los requerimientos.
    - `docs/diseno.md`, con la primera versión del diseño del flujo (commits `3752951` y `7febc98`).
- **Decisiones y motivos:**
  - Rehacer el repositorio: cambió el zip del starter en el portal y todavía no teníamos un avance grande.
  - Usar `development` y ramas por desarrollo: avanzar sin chocar con producción.
  - Diseño: estado en un único `state.json` (sin SQLite) y Basic LLM Chain con salida estructurada en n8n (en lugar de AI Agent).
  - Consultas con varias partes: quedan en `needs_review` y `reason` informa lo que sí se puede responder y qué se deriva.
- **Dificultades y cómo se investigaron:** el cambio del starter en el portal, que resolvimos empezando un repositorio nuevo.
- **Uso de IA o ayuda externa y cómo se verificó:** usamos IA para redactar `AGENTS.md` y el diseño. El diseño se contrastó con la especificación técnica, los criterios de evaluación y la base de conocimiento. El detalle está en `docs/bitacoraIA.md`.
- **Material generado que se corrigió o descartó y motivo:** se corrigió la línea "No responde parcialmente" del diseño porque contradecía el criterio para consultas con varias partes.
- **Próximos pasos y responsables:** en la instancia presencial del 8-dic, organizar y dividir el trabajo de los próximos 3 días y definir la frecuencia de las reuniones de avance (equipo).

### 8 de diciembre de 2026

- **Fecha y participantes:** 8-dic. Diego Arce, Eliza Curbelo, Jonathan Gomez.
- **Propósito de la sesión:** dejar el entorno funcionando para los tres y dividir el desarrollo.
- **Cambios realizados y evidencia asociada:**
  - Configuramos:
    - El compose en los equipos de todos para acceder al contenedor proporcionado.
    - La cuenta local de n8n en localhost, siguiendo la guía del proyecto.
    - La API key de Gemini (Google AI Studio) para usar Gemini en el nodo Basic LLM Chain.
  - Verificamos que el archivo de la base de conocimiento estuviera en la ruta indicada en Docker.
- **Decisiones y motivos:**
  - Dividir el desarrollo en tres partes para avanzar en paralelo:
    - Jonathan: lectura del archivo, validación de iteraciones pendientes, creación del archivo JSON y llamada al workflow local de n8n (Python).
    - Eliza: workflow en n8n local, desde el webhook que recibe a Python hasta el envío del JSON de respuesta.
    - Diego: lectura y validación de la respuesta, captura de errores, escritura del resultado en JSON y disparo de la siguiente ejecución.
  - Hacer una reunión diaria para seguir el avance de cada tramo.
  - Incorporar procesamiento por lotes, para que la solución escale si cargamos una cantidad de consultas muy superior a la de las pruebas.
- **Dificultades y cómo se investigaron:** algunos no teníamos Docker iniciado o instalado. Hicimos las instalaciones o ejecuciones que faltaban y terminamos la configuración.
- **Uso de IA o ayuda externa y cómo se verificó:** conversamos con los mentores del proyecto, que nos aclararon dudas sobre el método de procesamiento de las consultas.
- **Próximos pasos y responsables:**
  - Definir cómo separar las consultas en lotes y cuántas incluir en cada uno (equipo).
  - Jueves 10-dic: fecha estimada para terminar el desarrollo de cada tramo (cada responsable).
  - Viernes 11 y sábado 12-dic: pruebas y ajustes (equipo).
  - Domingo 13-dic: preparación de la presentación y la demo (equipo).
