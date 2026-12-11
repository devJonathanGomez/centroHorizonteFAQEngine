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

### 9 de diciembre de 2026

- **Fecha y participantes:** 9-dic. Diego Arce, Eliza Curbelo, Jonathan Gomez.
- **Propósito de la sesión:** desarrollar cada tramo e integrarlo en `development`.
- **Cambios realizados y evidencia asociada:**
  - Jonathan subió `processor.py` y los módulos de lectura y envío (PR #4). Diego subió la validación, los errores y la persistencia del estado (PR #5). Eliza trabajó el workflow de n8n en su rama. Todo quedó mergeado en `development`.
  - Qué va en cada archivo: `processor.py` orquesta los lotes, llama a n8n y registra los resultados; `consultas.py` lee el inbox y arma los lotes; `configuracion.py` carga `config.json` y `batch_size`; `validador.py` comprueba el contrato de 6 campos; `guardar_estado.py` carga y guarda `data/state.json`; `errores.py` define las excepciones; `http_client.py` viene dado.
  - Pruebas unitarias del validador (`test_validador.py`) y del guardado del estado (`test_guardar_estado.py`): 36 casos que se ejecutan con `python -m unittest` desde la raíz. Cubren el contrato, la validación por lote, que no se reenvíen las consultas finalizadas, el reintento de las que están en `error`, el rechazo de sobrescribir un estado corrupto y un corte a mitad de escritura. Los esperados se definieron antes de ejecutar. También se probó `processor.py` contra un servidor local que simula n8n.
- **Decisiones y motivos:**
  - Modularizar el procesador por responsabilidad (lectura del inbox, configuración, validación, estado y errores), con `processor.py` como punto de entrada. Motivo: separar responsabilidades y facilitar el mantenimiento y las pruebas; un cambio en una parte, por ejemplo una regla del contrato, no obliga a tocar las demás. La consigna de la tarea 2 permite módulos adicionales. Se mantuvo el estilo simple de funciones.
  - Validación: Python es la última barrera. El validador solo acepta o rechaza, junta todos los problemas de una respuesta y rechaza propiedades de más. No se exige `sources` no vacío en `needs_review`, porque la especificación lo permite. `validar_lote` revisa cada elemento de `results` por separado.
  - Estado: `state.json` es un diccionario por id (6 campos más `attempts` y `updated_at`), con escritura atómica después de cada consulta. No se reenvían `resolved` ni `needs_review`; los `error` se reintentan una vez por ejecución. Si el estado está corrupto, el programa avisa, termina con código 1 y no lo sobrescribe.
  - Se simplificaron la escritura con archivo temporal, la validación de la URL y la comprobación de tipos, y se evitó revalidar el contrato al cargar el estado.
  - Lotes: enviar cada lote en un solo JSON, por el rate limit de Gemini.
- **Uso de IA o ayuda externa y cómo se verificó:** asistencia en validaciones, en anticipar errores y en generar los archivos de pruebas. Diego revisó los casos y los esperados y los ejecutó antes del commit. El detalle está en `docs/bitacoraIA.md`.
- **Próximos pasos y responsables:**
  - Probar la integración entre Python y n8n (equipo).
  - Revisar y actualizar las pruebas antes de pasar a producción (Diego).

### 10 de diciembre de 2026

- **Fecha y participantes:** 10-dic. Diego Arce, Eliza Curbelo, Jonathan Gomez.
- **Propósito de la sesión:** probar el workflow publicado de punta a punta con las 12 consultas.
- **Cambios realizados y evidencia asociada:**
  - Se adaptaron en n8n la lectura, el parseo y el prompt para procesar el lote en una sola llamada a Gemini (PR #6 y PR #7).
  - Se renombraron los nodos en español y se agregaron notas explicativas por etapa.
  - Última corrida de punta a punta: 8 `resolved`, 4 `needs_review`, 0 `error`.
- **Decisiones y motivos:**
  - El workflow se había armado para una consulta por llamada, pero `processor.py` envía lotes (`{"queries":[{id,question}]}`) y espera `{"results":[...]}`. Se adaptó el workflow al lote. Esto se aparta de la especificación (un objeto por llamada) y se justificará en `docs/diseno.md`.
  - Se reemplazó un nodo Code en JavaScript, sugerido por el LLM, por un nodo Edit Fields, porque JavaScript no es parte de lo visto en la certificación.
  - Se ajustó el prompt para distinguir "la base niega algo" (`resolved`) de "la base no tiene la información" (`needs_review`).
- **Dificultades y cómo se investigaron:**
  - El lote de las consultas 006 a 010 fallaba con HTTP 500 porque el parser rechazaba la salida del modelo ("Model output doesn't fit required format"). Se corrigió activando el auto-fix con LLM en el nodo Basic LLM Chain.
  - La consulta 011 (cursos presenciales en enero de 2027) salía `resolved` aunque la base no tiene información sobre eso. Con el ajuste del prompt pasó a `needs_review`, y se verificó repitiendo las 12 consultas.
- **Uso de IA o ayuda externa y cómo se verificó:** comparación de la salida del workflow con el contrato de Python y ajuste de la política de estados. Cada cambio se validó con corridas reales y comparando los estados antes y después. El detalle está en `docs/bitacoraIA.md`.
- **Material generado que se corrigió o descartó y motivo:** se descartó el nodo Code en JavaScript sugerido por el LLM, por no estar en el temario.
- **Próximos pasos y responsables:** justificar los lotes en `docs/diseno.md` y completar `docs/pruebas.md`, el uso responsable de IA y el README (equipo).

### 10 de diciembre de 2026 (tarde): estructura del repositorio y documentación

- **Fecha y participantes:** 10-dic. Diego Arce, Jonathan Gomez.
- **Propósito de la sesión:** ordenar las carpetas del repositorio y preparar la documentación de la solución.
- **Cambios realizados y evidencia asociada:**
  - Jonathan reorganizó el código (commit `75daff9`, PR #9): los módulos de Python pasaron al paquete `centro_horizonte/`, el workflow a `n8n/workflow.json` y las pruebas a `tests/`. Agregó `tests/test_arranque.py`, que comprueba el arranque con `python -m centro_horizonte.processor`. Integró los cambios del workflow del PR #7 y resolvió los conflictos del PR #9 (`2bdcfb4`, `9381329`).
  - Diego creó la rama `feature/docs`: movió a `docs/` los documentos de la cátedra (`README.md` original, `especificacion_tecnica.md`, `criterios_evaluacion.md`, `guia_de_inicio.md`), agregó el README de la solución en la raíz y actualizó los enlaces de `AGENTS.md`.
  - `python -m unittest`: 37 pruebas, todas pasan.
- **Decisiones y motivos:**
  - Separar el código en un paquete, el workflow y las pruebas en carpetas propias, para que la raíz muestre solo lo necesario para ejecutar el proyecto.
  - El procesador se ejecuta como módulo y busca `config.json` en la raíz, así las rutas de `inbox/` y `data/` no cambian.
  - El README de la raíz describe la aplicación; el README del starter queda en `docs/README.md` como referencia de la consigna.
- **Uso de IA o ayuda externa y cómo se verificó:** asistencia para mover los archivos, redactar el README y comprobar en el código los comandos de ejecución y de pruebas. El detalle está en `docs/bitacoraIA.md`.
- **Próximos pasos y responsables:** decidir qué hacer con `centro_horizonte/estado.py` (sin uso) y abrir el PR de `feature/docs` a `development` (equipo).

### 11 de diciembre de 2026: aprendizaje posterior al desarrollo (clases y funciones)

- **Observación:** al revisar el paquete `centro_horizonte/` verificamos que conviven dos estilos. `guardar_estado.py` (`GuardarEstado`) y `validador.py` (`ValidadorContrato`) usan clases con métodos. `consultas.py`, `configuracion.py` y `processor.py` usan solo funciones. `errores.py` y `http_client.py` definen clases solo para las excepciones propias.
- **A qué lo atribuimos:**
  - Los módulos con clases cuidan algo que dura toda la corrida. `GuardarEstado` mantiene en memoria el contenido de `state.json` y concentra las reglas para modificarlo: no tocar consultas finalizadas, contar los intentos y escribir con un archivo temporal. `ValidadorContrato` agrupa varias revisiones del mismo resultado detrás de un único método público.
  - Los módulos con funciones hacen transformaciones sin estado: reciben datos y devuelven datos. Por ejemplo, leer un `.txt`, formar lotes, leer la configuración u orquestar un lote. En un procesador que corre una vez y termina, meter eso en objetos no aporta nada visible.
  - Las excepciones propias son clases porque en Python un tipo de error nuevo se crea así.
- **Ventajas y limitaciones en este proyecto:**
  - Clases: protegen el estado (solo `GuardarEstado` escribe `state.json`), esconden los detalles en métodos privados y se prueban fácil, creando una instancia con una ruta temporal. Como costo, suman código y una capa más para leer, y en un script corto pueden parecer ceremonia.
  - Funciones: son más directas de leer y de probar, comparando lo que entra con lo que sale, y encajan con el flujo lineal leer → enviar → validar → guardar. Como límite, si el estado tuviera que pasar por muchas funciones, habría que pasarlo como parámetro en cada llamada, y las reglas para modificarlo podrían quedar dispersas.
  - Mezclar los dos estilos no afecta el funcionamiento (las 37 pruebas pasan), pero el código se lee con dos criterios distintos. En un proyecto de este tamaño, ninguno de los dos enfoques es claramente mejor. Lo importante es poder justificar cada elección.

### 11 de diciembre de 2026 (tarde): pruebas previas al pase a main

- **Fecha y participantes:** 11-dic. Diego Arce.
- **Propósito de la sesión:** repetir las pruebas sobre lo último de `development` antes de pasar a `main`.
- **Cambios realizados y evidencia asociada:**
  - 37 pruebas unitarias OK y prueba de humo con un n8n simulado (fallos, reintento, nada pendiente y n8n apagado), todo como se esperaba.
  - Corridas reales con las 12 consultas públicas y los casos propios 013 a 016. El registro completo está en `docs/pruebas.md`.
  - Se publicó en n8n el prompt del repositorio (fix 015, PR #11), que no estaba publicado.
  - Se cambió el orden del esquema de salida para que `status` vaya al final (PR #15). La 011 pasó de fallar 5 de 5 a salir bien en las 12 corridas con el orden nuevo: 10 repeticiones en copias del workflow, la corrida 8 y la ronda final previa a `main`.
  - Se borró `centro_horizonte/estado.py` (PR #21).
- **Decisiones y motivos:**
  - Borrar `estado.py`: durante la verificación previa a `main` se comprobó que ningún módulo ni prueba lo importa. Resuelve el pendiente del 10-dic. Después del borrado, las 37 pruebas y la corrida con n8n simulado siguen sin errores.
  - Poner `status` al final del esquema: el modelo decidía el estado antes de escribir la respuesta. Cuatro cambios de texto en el prompt no lo corrigieron.
  - Publicar el workflow cada vez que cambia `n8n/workflow.json` y comprobar que lo publicado coincide con el repositorio.
- **Uso de IA o ayuda externa y cómo se verificó:** asistencia para ejecutar las corridas, comparar versiones del workflow y leer los datos de las ejecuciones de n8n. Cada cambio se verificó con corridas repetidas y comparando con lo esperado. El detalle está en `docs/bitacoraIA.md`.
- **Próximos pasos y responsables:** pasar `development` a `main` (equipo).
