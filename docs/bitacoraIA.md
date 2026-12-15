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

## 2026-12-07 · Salida de las consultas con varias partes

### Pedido original

> en esta parte: Consultas con varias partes [...] estaria bueno colocar qué es lo que va en el output ya que nos interesa que se envíe al usuario la respuesta de lo que sí puede responder y que diga que se deriva sobre lo otro

### Cambios realizados

- En `docs/diseno.md`, la sección «Consultas con varias partes» ahora define el contenido de la salida. La consulta queda en `needs_review`, pero `reason` informa primero lo que sí se puede responder, luego qué parte se deriva a revisión humana y por último el motivo.
- Se eligió `reason` y no `answer` porque `especificacion_tecnica.md` exige `answer = null` en `needs_review` y fija las seis propiedades del contrato. Se registraron como alternativas descartadas agregar un campo propio o completar `answer`, y se anotó que cambiar el contrato requiere acordarlo con el mentor.
- Se agregó un ejemplo ilustrativo de `reason` para `consulta_009` y se amplió la tabla de las consultas 009 a 012 con las columnas «Se informa en reason», «Se deriva y por qué» y «Estado esperado». Se dejó constancia de que `sources` cubre las fuentes de la parte informada y las de la derivación, y de la consecuencia para las pruebas.
- En «Problema y alcance» se corrigió la línea «No responde parcialmente», que contradecía este criterio. Ahora aclara que no se marca como `resolved` una consulta con una parte sin respaldo, pero que el motivo informa lo que sí puede responderse.
- No se incluyó el cambio de `.gitignore` (línea `Claude outputs/`), que no corresponde a este objetivo.

### Mensaje del commit

`docs: definir la salida de las consultas con varias partes`

### Verificaciones realizadas

- Se contrastó con `especificacion_tecnica.md`: `answer` null y `reason` no vacío en `needs_review`, derivación del conjunto cuando una parte lo requiere y que no se exige responder parcialmente dentro de `answer`.
- Se verificó contra `knowledge_base.md` cada hecho que la tabla propone informar: edad mínima de 16 años, formulario electrónico, correo y confirmación por correo, y duraciones de ocho, seis y cuatro semanas.
- Se comprobó que la bitácora solo recibió líneas agregadas al final y que el diseño no quedó con la contradicción en la sección de alcance.

## 2026-12-07 · Bitácora del equipo del 1 y 7 de diciembre

### Pedido original

> Hagamos la bitacora del martes pasado 1-dic y la de hoy 7-dic.
> 1-dic:
>
> * organizacion de horarios de trabajo (decidimos dedicarle full-time la semana del 7 al 11-dic en la medida que nos podamos tomar tiempos libres de trabajo y responsabilidades extra).
> * creamos un primer repositorio con el zip indicado en el momento por el portal del curso y añadimos colaboradores.
> * comenzamos a esbozar un diseño preliminar del flujo de la aplicacion par acontinuar en la siguiente instancia
>
> 7-dic:
>
> * debido a un cambio en el zip file de starter del portal, y al no tener aun un gran avance, decidimos crear desde cero un repositorio y subir los nuevos archivos. configuramos colaboradores y clonamos cada uno en su terminal.
> * creamos rama development para avanzar allí todo el desarrollo sin chocar con main (rama producción) y decidimos crear ramas con los desarrollos específicos que cada uno vaya llevando, previo a subir a development.
> * Creamos files Agents.md, bitacoraIA.md y bitacora.md como agente de cabecera del proyecto que principalmente nos ayude a redactar decisiones y avances de código pequeños con explicaciones, considerando los requerimientos del proyecto en todo momento.
> * Creamos file diseño.md con la primera versión del diesño del flujo del desarrollo.
> * Acordamos aprovechar la instancia presencial de mañana para organizar y dividir el trabajo de los próximos 3 días en principio, y la frecuencia de reuniones de actualizacion de avances.
>
> Dame tu version del registro de bitacora.md asi la revisamos antes de crear el registro en el file

### Indicaciones posteriores

> falta Eliza Curbelo como integrante

> no repitas creamos di creamos: y luego bullets

> dale

> Sí

### Cambios realizados

- Se creó `docs/bitacora.md` con la estructura de `plantillas/bitacora.md`: integrantes y acuerdos, y las entradas del 1 y del 7 de diciembre. El usuario revisó la propuesta y confirmó antes de crear el archivo.
- Además de lo dictado por el usuario, la IA propuso en la entrada del 7 de diciembre las referencias a commits, las decisiones de diseño, el uso de IA y su verificación, y el material corregido, tomados del repositorio y de esta bitácora.
- Se agregó a Eliza Curbelo como integrante y se la incluyó como participante en ambas fechas. Los elementos creados el 7 de diciembre se agruparon bajo «Creamos:».
- Se agregó esta entrada al final de `docs/bitacoraIA.md`.

### Mensaje del commit

`docs: registrar la bitácora del 1 y 7 de diciembre`

### Verificaciones realizadas

- Se comprobó que `docs/bitacora.md` no existía antes de crearlo.
- Se comprobó que `docs/bitacoraIA.md` solo recibió líneas agregadas al final.

## 2026-12-08 · Bitácora del equipo del 8 de diciembre

### Pedido original

> Te voy diciendo cosas para que vayas armando la bitácora de hoy, no escribas aun ningun archivo del proyecto, cuando lo terminemos ahi sí crearemos una rama específica de bitacora1208.
>
> * Configuraciones del compose para todos los integrantes para tener acceso al contenedor proporcionado.
>    * Problemas: No disponíamos al momento del docker iniciado, o bien alguno no tenía instalado docker. Allí procedimos con las instalaciones o ejecuciones faltantes y terminamos de configurar.
>    * Se verificaron que tengamos el file de kb en la ruta indicada en el docker.
> * Configuramos las cuentas de n8n en localhost tal como indicaba la guía del proyecto.
>    * seteamos la cuenta local de n8n
>    * configuramos la gemini api key de ai studio de google para poder utilizar Gemini en el nodo Basic LLM Chain
> * Separamos las tareas de desarrollo en 3 secciones paralelizables:
>    * Lectura de file hasta llamada a n8n (Python) --> Jonathan
>    * Workflow en n8n local desde webhook desde python hasta envío de json respuesta a python. --> Eliza
>    * Lectura y validación de respuesta, captura de errores, escritura de respuesta en json y trigger de nueva ejecución. --> Diego
> * Coordinamos reunion diaria de avances en cada tramo, con ETA jueves para pasar a pruebas y ajustes día viernes y sábado, y preparación de preparación y demo día domingo.
>
> No escribas archivos aun, solamente mostrame un borrador de cómo quedaría

### Indicaciones posteriores

> en la división de Jonathan podemos agregar un poquito más, debería ser algo como lectura del file, validación de iteraciones pendientes, creación de json file y llamada a workflow n8n local.

> generemos la rama desde development, escribamos en el file de docs/bitacora.md y yo lo mando al repo de github para mergear

> ya estoy parado en la rama que creé bitacora1208

### Cambios realizados

- En `docs/bitacora.md` se agregó la entrada del 8 de diciembre y se actualizó la línea «Responsabilidades iniciales» con la división acordada.
- La IA redactó a partir de los puntos del usuario, interpretó «preparación de preparación y demo» como preparación de la presentación y la demo, y asumió la participación de los tres integrantes.
- Se agregó esta entrada al final de `docs/bitacoraIA.md`.

### Mensaje del commit

`docs: registrar la bitácora del 8 de diciembre`

### Verificaciones realizadas

- Se comprobó que la rama `bitacora1208` incluía el merge de `BitacoraYDiseno` antes de editar.
- Se comprobó que `docs/bitacoraIA.md` solo recibió líneas agregadas al final.
- La configuración de Docker, n8n y Gemini se registra según lo informado por el usuario; la IA no la ejecutó ni la comprobó.

## 2026-12-08 · Procesamiento por lotes en la bitácora del equipo

### Pedido original

> Debemos agregar un registro de hoy en la bitacora.md en la misma rama bitacora1208:
>
> * Conversamos con los mentores del proyecto y nos aclararon dudas sobre el método de procesamiento de preguntas. Optamos por incorporar un procesamiento por lotes, y vamos a buscar un formato de separación por determinada cantidad de preguntas, para que sea escalable si cargamos un número muy superior a las pruebas.
>
> Dejemos mejorada la redacción deeste registro en la bitácora y haz el commit a la misma rama

### Cambios realizados

- En la entrada del 8 de diciembre de `docs/bitacora.md` se agregaron la decisión de procesar por lotes y su motivo, la consulta a los mentores como ayuda externa y la definición de los lotes como próximo paso.
- No se modificó `docs/diseno.md`, que todavía no describe el procesamiento por lotes.
- Se agregó esta entrada al final de `docs/bitacoraIA.md`.

### Mensaje del commit

`docs: registrar la decisión de procesar por lotes`

### Verificaciones realizadas

- Se comprobó que `docs/bitacoraIA.md` solo recibió líneas agregadas al final.
- La conversación con los mentores se registra según lo informado por el usuario.

## 2026-12-09 · Envío de consultas pendientes por lotes

### Pedido original

> Desarrollen el programa que leerá las consultas, las enviará a n8n y conservará sus resultados entre ejecuciones.\
> \
> Instrucciones:\
> Creen processor.py como punto de entrada y documenten en el README.md cómo ejecutarlo.\
> Lean la configuración y los archivos .txt de inbox/. Utilicen el nombre del archivo sin extensión como identificador de cada consulta.\
> Envíen las consultas mediante la función call_n8n proporcionada en http_client.py.\
> Validen la estructura de las respuestas según el contrato JSON del proyecto: campos obligatorios, tipos, valores permitidos, coincidencia del identificador y coherencia entre status, answer, reason y sources.\
> Mantengan un diccionario de estados indexado por identificador y guárdenlo como JSON:\
> Si existe un archivo de estado, carguen su contenido.\
> Si todavía no existe, comiencen con un diccionario vacío.\
> Las consultas con estado resolved o needs_review no deben volver a enviarse.\
> Las consultas con estado error deben poder reintentarse en una ejecución posterior.\
> \
> Resultado esperado:\
> El programa procesa las consultas pendientes y persiste sus resultados. Al ejecutarlo nuevamente con el mismo inbox, omite las consultas finalizadas y permite reintentar las que quedaron en error, sin realizar reintentos indefinidos.\
> La validación de Python comprueba el contrato de respuesta. La fundamentación de las respuestas de Gemini se revisará durante las pruebas del equipo.\\\
> \
> aydame a crear processor.py (solo al parte de Jonathan) explicandome cada funcion y metodo usado paso a paso, usa python en un nivel basico y poco de intermedio, modulariza funciones auxiliares y crea los .py correspondientes para dejas solo el flujo principal/osquertacion en processor.py, ten en cuanta que todavia no existe el flujo de n8n para hacer prueas, no asumas nada, preguntame por informacion o desiciones faltantes

### Aclaraciones del usuario

> Mostrar el JSON en consola y dejar el punto de integración para Diego
>
> recorrer todos los pendientes y enviar lotes (cantidad de items configurable) a n8n para que los procese
>
> Enviar {"queries": [...]} y recibir {"results": [...]}
>
> 5 consultas por POST

### Cambios realizados

- `processor.py` coordina la ejecución. Usa el nombre sin extensión como identificador, selecciona pendientes, hace un POST por lote mediante `call_n8n` y muestra la respuesta JSON en consola. El punto para integrar la validación y el guardado de resultados está después de la llamada.
- `configuracion.py` lee los campos del JSON local y comprueba que `batch_size` sea un entero positivo. `config.example.json` muestra el valor de cinco consultas. Ese valor también se usa cuando una configuración anterior carece del campo.
- `consultas.py` enumera los `.txt` en orden por nombre, lee el contenido en UTF-8 y entrega grupos consecutivos con un último lote parcial cuando corresponde.
- `estado.py` carga el estado existente o crea el archivo con `{}` usando apertura exclusiva. Comprueba que el estado sea un diccionario con registros que tengan un `status` conocido. Selecciona las consultas nuevas y las que quedaron en `error`. Un estado inválido detiene el envío y conserva el archivo para revisión.
- `README.md` documenta la configuración, el comando de ejecución y el formato `queries` y `results` acordado para los lotes. La validación de las respuestas y el registro de resultados y errores del Webhook quedan para la integración de Diego.

### Mensaje del commit

`feat: enviar consultas pendientes a n8n por lotes`

### Verificaciones realizadas

- Con Python 3.12 y archivos sintéticos en directorios temporales, se simuló la respuesta HTTP sin abrir una conexión. El cliente hizo cuatro POST para siete consultas con un máximo de dos por lote. Se verificaron el método, la URL, el cuerpo JSON, el texto UTF-8 y la impresión de `results`.
- Con un estado precargado, se omitieron `resolved` y `needs_review` y se incluyó `error` en un nuevo envío. Los registros previos se conservaron. Un fallo de conexión simulado produjo un solo intento. Un estado inválido se conservó intacto y produjo cero llamadas.
- Se probó la ejecución de `processor.py` desde otro directorio con un inbox vacío. Creó el estado inicial y pudo iniciarse nuevamente con la configuración anterior. Se verificó que los tamaños inválidos se rechazan y que Git ignora `config.json` y `data/state.json`.
- Quedó pendiente la prueba con el workflow real de n8n y la revisión de las respuestas de Gemini.

## 2026-12-09 · Validación y guardado del estado (Diego)

### Resumen

Se integró la parte de validación, errores y persistencia sobre el envío por lotes de Jonathan. Con asistencia de IA se diseñó y escribió el código, que Diego revisó y decidió. No se registran los prompts, solo este resumen.

- `errores.py`: define `ErrorContrato`, que guarda la lista de problemas encontrados, y `ErrorEstadoCorrupto`.
- `validador.py`: `ValidadorContrato.validar` comprueba un resultado (seis campos, valores permitidos, id igual al enviado y coherencia entre `status`, `answer`, `reason` y `sources`). `validar_lote` aplica esa validación a cada elemento de `{"results": [...]}`. Un elemento inválido, faltante o repetido solo afecta a su id. Una envoltura inválida afecta a todo el lote.
- `guardar_estado.py`: `GuardarEstado` carga y guarda `data/state.json` con escritura atómica (archivo temporal y reemplazo). No reenvía `resolved` ni `needs_review`, reintenta los `error` y cuenta los intentos. Si el archivo está corrupto, informa y no lo sobrescribe.
- `processor.py`: se completó el punto de integración que dejó Jonathan. Una consulta vacía o ilegible se registra como `error` sin enviarla. Si falla la llamada a n8n, todo el lote queda en `error`. Si la respuesta es válida, cada consulta se guarda por separado. Al final se imprime un resumen. El programa devuelve 1 si la configuración o el estado impiden arrancar.
- `estado.py` de Jonathan queda sin uso, porque `GuardarEstado` cubre su función. Está pendiente decidir con él si se elimina.

### Decisiones

- Se rechazan las propiedades de más en la respuesta, no solo las que faltan.
- Una consulta `fuera_de_alcance` no puede quedar `resolved`.
- Cada consulta se guarda en disco apenas se registra, para conservar el avance si el programa se corta.
- Mejora pendiente: guardar el lote completo en una sola escritura, con la contrapartida de perder el avance parcial si hay un corte.

### Mensaje del commit

`feat: validar las respuestas por lote y guardar el estado`

### Verificaciones realizadas

- 36 pruebas unitarias del validador y del guardado del estado, ejecutadas en una copia temporal con Python 3.10. Todas pasan. Esas pruebas se agregan al repositorio en el commit siguiente.
- Cinco ejecuciones de `processor.py` contra un servidor local que simula n8n: respuesta con resultados mezclados, n8n caído, envoltura inválida, recuperación de los errores y una ejecución sin consultas pendientes. Los estados quedaron como se esperaba y la última ejecución no envió nada.
- Con un `state.json` corrupto, el programa terminó con código 1 y el archivo quedó idéntico.
- Pendiente: probar con Python 3.11 o posterior, con el workflow real de Eliza y con las respuestas reales de Gemini.

## 2026-12-09 · Pruebas unitarias del validador y del guardado (Diego)

### Resumen

Se agregaron las pruebas unitarias de los módulos del commit anterior, escritas con asistencia de IA y revisadas por Diego. No se registran los prompts, solo este resumen.

- `test_validador.py` (26 pruebas): contrato de las seis propiedades, valores permitidos, coherencia entre `status`, `answer`, `reason` y `sources`, y la validación por lote (envoltura inválida, id faltante, repetido o desconocido).
- `test_guardar_estado.py` (10 pruebas): persistencia en disco, consultas finalizadas que no se reenvían, reintento de los `error` con conteo de intentos, estado corrupto que no se sobrescribe y corte durante la escritura.
- Se ejecutan desde la raíz con `python -m unittest`.

### Mensaje del commit

`test: agregar pruebas unitarias del validador y del guardado del estado`

### Verificaciones realizadas

- Las 36 pruebas pasan desde la raíz del repositorio con Python 3.10.
- Pendiente: ejecutarlas con Python 3.11 o posterior y documentar los casos y resultados esperados en `docs/pruebas.md`.

## 2026-12-10 · Organización del procesador, el workflow y las pruebas

### Pedido original

> Sí, aplicá esa estructura de carpetas. Ajustá los imports y el README, verificá el nuevo comando de arranque y corré las pruebas. Crea nuevas pruebas segun lo consideres nesesario

### Cambios realizados

- Se creó `centro_horizonte/__init__.py` y se movieron al paquete `configuracion.py`, `consultas.py`, `errores.py`, `estado.py`, `guardar_estado.py`, `http_client.py`, `processor.py` y `validador.py`. `processor.py`, `guardar_estado.py` y `validador.py` usan imports relativos al paquete. El punto de entrada busca `config.json` en la raíz del repositorio para conservar las rutas relativas de `inbox/` y `data/`.
- Se trasladó `workflow.json` a `n8n/workflow.json` con el mismo contenido. `compose.yaml` y `config.example.json` quedaron en la raíz, donde el montaje de `knowledge/` y la configuración de ejemplo siguen apuntando a las carpetas existentes.
- Se movieron `test_guardar_estado.py` y `test_validador.py` a `tests/`. Se actualizaron los imports y la referencia simulada a `os.replace`. Se agregó `tests/__init__.py` para conservar el descubrimiento desde la raíz con `python -m unittest`.
- La nueva prueba `tests/test_arranque.py` ejecuta el módulo como un proceso independiente en una copia temporal. Parte de `config.example.json`, un inbox vacío y un estado sintético. Comprueba el código de salida, la lectura del estado y el resumen sin necesidad de una conexión a n8n.
- `README.md` documenta las carpetas, la importación del workflow, los comandos de arranque y pruebas, y el resumen en consola que emite el procesador actual. `docs/diseno.md` identifica el procesador y el workflow con sus nuevas rutas.

### Mensaje del commit

`refactor: organizar el procesador, el workflow y las pruebas`

### Verificaciones realizadas

- `python -m unittest` pasó las 37 pruebas con Python 3.15.2. Se corrigió la referencia a `guardar_estado` que la primera corrida detectó en el mock de escritura.
- `python -m centro_horizonte.processor` terminó con código 0 dentro de la prueba de arranque. Leyó `config.json` desde la raíz de la copia temporal, encontró el inbox vacío y mostró `1 resolved` a partir del estado precargado.
- El workflow conservó el mismo hash de Git, se leyó como JSON válido y `docker compose config --quiet` aceptó la configuración.
- Quedó pendiente la prueba integrada con una instancia activa de n8n y Gemini.

## 2026-12-10 · Prueba integrada con n8n y Gemini

### Pedido original

> Ahora hacé la prueba integrada con n8n y Gemini usando las consultas sintéticas. Verificá que el procesador guarde los resultados y que al correrlo de nuevo no reenvíe las consultas finalizadas.

### Procedimiento y decisiones

- Se importó una copia local de `n8n/workflow.json` en n8n 2.46.5 porque el borrador que ya existía difería del archivo versionado. La copia usó la credencial local de `gemini-3.5-flash-lite` y una ruta de webhook exclusiva para esta prueba. El procesador se ejecutó con copias temporales de los archivos de entrada, configuración y estado.
- Se enviaron las doce consultas de `inbox/` en un POST por pasada, con el tamaño de lote de 15 que estaba configurado localmente. Se midieron los POST, los estados escritos y el número de intentos.
- Para aislar el guardado y el descarte de consultas finalizadas, se hizo un control con un adaptador HTTP temporal. Envió las consultas de a una al mismo n8n real y reunió las respuestas de Gemini bajo `results`. Se usaron `consulta_001` y una consulta sintética adicional fuera de alcance.
- `docs/bitacoraIA.md` reúne la evidencia de esta iteración. El adaptador, el estado y la configuración de prueba se usaron solo durante la ejecución.

### Mensaje del commit

`docs: registrar la prueba integrada con n8n y Gemini`

### Verificaciones realizadas

- Primera pasada directa: un POST con doce consultas, HTTP 200 y doce registros `error` con un intento cada uno. El validador indicó que la respuesta del lote carecía de la lista `results`.
- Segunda pasada directa: un POST con las mismas doce consultas, HTTP 200 y doce registros `error` con dos intentos cada uno. La prueba directa no llegó a generar estados finales.
- Se envió `consulta_001` con la estructura individual `{id, question}`. El mismo webhook devolvió HTTP 200 y un resultado `resolved` que pasó la validación del contrato individual.
- En el control con el adaptador temporal, el procesador guardó `consulta_001` como `resolved` y la consulta fuera de alcance como `needs_review`, ambas con un intento. Se compararon los campos persistidos con las respuestas reales recibidas. La segunda pasada hizo cero POST y el archivo de estado quedó idéntico byte por byte.
- Pasaron las 37 pruebas con `python -m unittest`. Se despublicó la copia local de prueba y, tras comprobar que no había otros workflows activos ni ejecuciones en curso, se reinició n8n para retirar el registro del webhook. El servicio volvió a responder HTTP 200 y no quedó registrado el webhook temporal.
- Pendiente para la integración directa: el procesador intercambia lotes con `queries` y `results`, mientras que el workflow exportado lee `id` y `question` del cuerpo y devuelve un resultado individual.

## 2026-12-10 · Aplicación local del merge del PR #7

### Pedido original

> 1d005589e04cccd7eca4763560740ce8111ba5de aplica los cambios de este commit a mi rama local

### Cambios realizados

- Se aplicó a `codex/tidyFolders` el delta del merge `1d005589e04cccd7eca4763560740ce8111ba5de` respecto de su primer padre, `3848a48`, que pertenece al historial de la rama local. Git incorporó el cambio en `n8n/workflow.json`, la ubicación del workflow después de la reorganización, sin conflictos.
- Se agregó esta entrada a `docs/bitacoraIA.md` para registrar el origen y la verificación. El mensaje del commit identifica el merge de origen.

### Mensaje del commit

`chore: aplicar cambios del workflow del PR #7`

### Verificaciones realizadas

- El archivo `n8n/workflow.json` aplicado y preparado coincide byte por byte, según el objeto de Git, con `workflow.json` del merge solicitado. El JSON contiene 13 nodos y quedó una única copia del workflow en el repositorio.
- `python -m unittest` pasó las 37 pruebas y el diff preparado pasó `git diff --cached --check`. La verificación de esta iteración cubrió la aplicación del merge y las pruebas locales.

## 2026-12-09 · Uso de IA en el desarrollo del 9 de diciembre

### Resumen

La IA se usó para revisar validaciones y anticipar errores, más que para generar código.

- Prompt relevante (Diego): revisar `processor.py` y proponer cómo separarlo en módulos según el contexto del proyecto, por ejemplo validar y guardar en archivos distintos. Consideración: se separó por responsabilidad para facilitar el mantenimiento y las pruebas. La revisión también detectó que se enviaba una consulta por llamada y no el lote acordado, y una regla de `sources` más estricta que la especificación.
- Prompt relevante (Diego): cómo organizar la validación y el estado. Se propusieron clases por responsabilidad; el equipo prefirió funciones simples, más fáciles de defender.
- Pruebas: los hilos de asistencia propusieron los casos (contrato, errores de n8n, estado corrupto, corte a mitad de ejecución) y el esqueleto de los tests. Diego revisó los casos y los esperados y los ejecutó antes del commit. Se revisarán y actualizarán antes de pasar a producción.
- n8n: Eliza se apoyó en la IA para contrastar el diseño del workflow con `diseno.md`, `especificacion_tecnica.md`, `compose.yaml`, la base documental y las 12 consultas. De ahí salieron la lectura de la base solo desde `/files/knowledge/`, el timeout de 60 s, la temperatura 0 con esquema JSON estricto, la regla de no obedecer instrucciones dentro de la consulta y la política `resolved`/`needs_review`. Con apoyo de IA se resolvieron el nombre interno en inglés de un nodo referenciado y el error 404 de los modelos Gemini 2.5 (se pasó a Gemini 3.5 Flash Lite).

## 2026-12-10 · Uso de IA en las pruebas de punta a punta y bitácora del 9 y 10 de diciembre

### Resumen

- Prompt relevante (Diego): comparar la salida del workflow con el contrato de Python. Se detectó que el workflow esperaba una consulta única y Python envía lotes. Consideración: se adaptó el workflow al lote con una sola llamada a Gemini; el `id` pasó al esquema del parser y Python valida que los ids coincidan.
- Sugerencia descartada: el LLM propuso un nodo Code en JavaScript; Diego lo descartó por no estar en el temario y se usó Edit Fields. La limpieza queda a cargo del validador de Python.
- Prompt relevante (Diego): "la consulta_011 no tiene base documental para basar que se dicten o no los cursos, asi que debe ser needs_review, dame el cambio en el prompt para responder correctamente en estas logicas". Se separó "la base niega algo" de "la base no tiene la información" y se verificó repitiendo las 12 consultas.
- Consideración: las respuestas del LLM no se tomaron como correctas por defecto. Cada cambio se validó con corridas reales y comparando los estados antes y después.

### Pedido original

> aplica los cambios en bitacora entonces registrando lo que conversamos para el 9 y 10 de diciembre

### Cambios realizados

- `docs/bitacora.md`: se agregaron las entradas del 9 y del 10 de diciembre.
- `docs/bitacoraIA.md`: se agregaron esta entrada y la del 9 de diciembre.

### Mensaje del commit

`docs: bitácora 9 y 10 de diciembre`

### Verificaciones realizadas

- Corridas de `processor.py` contra el workflow publicado: el lote 006 a 010 fallaba con HTTP 500 hasta activar el auto-fix; después, 9 `resolved`, 3 `needs_review`, 0 `error`. Con el ajuste del prompt, en una corrida desde cero: 8 `resolved`, 4 `needs_review`, 0 `error`.
- 36 pruebas unitarias ejecutadas con `python -m unittest`: todas pasan.
- Se revisó el diff para comprobar que solo se agregaron líneas al final de las dos bitácoras.

## 2026-12-10 · Resolución de los conflictos del PR #9

### Pedido original

> Resolvé los dos conflictos del PR #9. Dejá solo n8n/workflow\.json, conservá todas las entradas de la bitácora, corré las pruebas y subí el cambio a la rama del PR

### Cambios realizados

- Se incorporó `development` (`e50deff`) a `codex/tidyFolders`, la rama del PR #9. Se resolvió el conflicto de `workflow.json` conservando únicamente `n8n/workflow.json`. El contenido coincide con el que ya tenían ambas ramas.
- Se conservaron las tres entradas de `docs/bitacoraIA.md` que ya estaban en la rama del PR y se agregaron las dos entradas de `development` antes de esta entrada. Se integró la versión de `docs/bitacora.md` de `development` sin editar su contenido.

### Mensaje del commit

`merge: resolver los conflictos del PR #9`

### Verificaciones realizadas

- `python -m unittest` pasó las 37 pruebas con Python 3.15.2.
- Se compararon las bitácoras con los objetos de las ramas de origen y se comprobó que se conservaron todas las entradas. El JSON del workflow es válido, coincide con el de `development` y existe solo en `n8n/workflow.json`.
- Docker Compose aceptó la configuración con `docker compose config --quiet`.

## 2026-12-10 · Mover los documentos del starter a docs/

### Pedido original

> ya tenemos la estructura de carpetas del repositorio en la rama development hagamos una rama de doc: readme.md pruebas.md y orden de files. En esta rama vamos a tener el commit por este docu de readme, pero antes debemos mover a docs los siguientes archivos: README.md, criterios_evaluacion.md, especificacion_tecnica.md, guia_de_inicio.md que ya estan en la rama development sueltos pasemoslo a la carpeta docs. El readme este nuevo queda en la raiz del repo como estaba este que movemos

### Cambios realizados

- Se creó la rama `feature/docs` desde `development` actualizada (`5b48f3a`).
- Se movieron con `git mv`, sin editar su contenido, `README.md`, `criterios_evaluacion.md`, `especificacion_tecnica.md` y `guia_de_inicio.md` desde la raíz a `docs/`.
- El README del starter queda en `docs/README.md` como referencia de la consigna. La raíz recibirá el README de la solución en el próximo commit de esta rama.
- No se editaron `AGENTS.md` ni `docs/bitacora.md`, porque requieren un pedido explícito.
- Enlaces que quedaron rotos y no se corrigieron en este commit:
  - `AGENTS.md:3`: `especificacion_tecnica.md`, `criterios_evaluacion.md` y `guia_de_inicio.md` apuntan a la raíz; ahora están en `docs/`.
  - `docs/README.md:21-23`: `centro_horizonte/`, `n8n/workflow.json` y `tests/` se resuelven relativos a `docs/`.
  - `docs/README.md:43`: `n8n/workflow.json`, mismo motivo.
  - Los enlaces entre los documentos movidos siguen funcionando porque quedaron juntos en `docs/`.

### Mensaje del commit

`docs: mover documentos del starter a docs/`

### Verificaciones realizadas

- `git pull --ff-only` de `development` fue fast-forward y el árbol de trabajo estaba limpio antes de empezar.
- `git status` muestra los cuatro archivos como renombrados al 100 %.
- `git grep` de los cuatro nombres y una comprobación de los enlaces relativos de los archivos movidos y de `AGENTS.md` identificaron los enlaces rotos listados arriba.
- Se revisó `git diff --cached --stat` antes del commit.

## 2026-12-10 · README de la solución

### Pedido original

> ya tenemos la estructura de carpetas del repositorio en la rama development hagamos una rama de doc: readme.md pruebas.md y orden de files. En esta rama vamos a tener el commit por este docu de readme [...] El readme este nuevo queda en la raiz del repo como estaba este que movemos, y luego te agrego desde otro hilo el doc de pruebas.

### Cambios realizados

- `README.md` nuevo en la raíz, basado en el borrador revisado en el hilo: qué hace y qué no hace el sistema, arquitectura (diagrama Mermaid y tabla de responsabilidades), estructura del repositorio, requisitos, instalación, uso, formato de entrada y salida, archivo de estado, manejo de errores, pruebas, uso responsable de IA, limitaciones y enlaces a la documentación.
- Se completaron los datos que el borrador dejaba marcados para verificar en el código:
  - `centro_horizonte/estado.py`: define `cargar_o_crear_estado` y `es_pendiente`, pero `git grep` muestra que ningún módulo lo importa. Se lo describe como versión anterior sin uso por ahora, reemplazada por `guardar_estado.py`.
  - `config.json`: `processor.py` lo busca en `RUTA_CONFIGURACION = Path(__file__).resolve().parent.parent / "config.json"`, es decir en la raíz del repositorio, y resuelve `inbox_dir` y `state_file` desde esa carpeta. Los comandos `cp` y `Copy-Item` en la raíz quedaron como estaban.
  - Comando de ejecución: `python3 -m centro_horizonte.processor` (macOS/Linux) y `python -m centro_horizonte.processor` (Windows). Se aclaró que `python centro_horizonte/processor.py` falla por las importaciones relativas.
  - Pruebas: `python3 -m unittest -v` / `python -m unittest -v`, con la cantidad de pruebas y lo que cubre `test_arranque.py`.
- La tabla de estructura y el diagrama coinciden con el árbol de `feature/docs`; no hubo que corregirlos.
- Quedan dos enlaces a archivos que todavía no existen: `docs/pruebas.md` (llega desde otro hilo) y `presentacion/README.md`.

### Mensaje del commit

`docs: agregar README de la solución`

### Verificaciones realizadas

- `python3 -m unittest -v` y `python3 -m unittest discover -s tests -v` con Python 3.15.2: `Ran 37 tests ... OK` en ambos casos.
- `python3 centro_horizonte/processor.py` termina con `ImportError: attempted relative import with no known parent package`, lo que confirma que hay que ejecutarlo como módulo.
- Se ejecutó `python3 -m centro_horizonte.processor` sin n8n en una copia temporal fuera del repositorio, con una consulta sintética y un Webhook inaccesible: `Resumen: 0 resolved, 0 needs_review, 1 error.`, y el estado registró el error de conexión rechazada. No se crearon archivos en el repositorio.
- `grep` confirmó que no queda ningún marcador `{{VERIFICAR` en `README.md`. Los enlaces relativos apuntan a archivos existentes, salvo los dos pendientes indicados arriba.
- Se revisó `git diff --cached --stat` antes del commit.

## 2026-12-10 · Referencias de AGENTS.md a docs/

### Pedido original

> edita agents.md para actualizar las referencias y luego commitea este document (sin agregar a claude como asistente en el commit) y tomemeos del hilo del docs de pruebas.md el archivo para hacer otro commit (en realidad dile que lo commitee quitando la referencia a claude. Tambien debemos hacer el registro en las bitácoras por estos los archivos de esta rama qeu creamos y por el reordenamiento de las carpetas que hizo Jonathan

### Cambios realizados

- `AGENTS.md`: los enlaces a la especificación técnica, los criterios de evaluación y la guía de inicio ahora apuntan a `docs/especificacion_tecnica.md`, `docs/criterios_evaluacion.md` y `docs/guia_de_inicio.md`, donde quedaron después del commit `26bf50f`. No se cambió ningún otro texto.
- A pedido de Diego, el mensaje del commit no incluye la línea de coautoría del asistente.
- `docs/pruebas.md` se commitea por separado desde su propio hilo. La entrada de `docs/bitacora.md` sobre esta rama y el reordenamiento de carpetas de Jonathan se propone aparte, porque ese archivo requiere confirmación antes de editarlo.

### Mensaje del commit

`docs: actualizar las referencias de AGENTS.md a docs/`

### Verificaciones realizadas

- Los cuatro enlaces relativos de `AGENTS.md` apuntan a archivos existentes.
- El diff de `AGENTS.md` cambia solo la línea 3; el de `docs/bitacoraIA.md` solo agrega líneas al final.
- Se revisó `git diff --cached --stat` antes del commit.

## 2026-12-10 · Registro de pruebas (docs/pruebas.md)

Autor: Diego Arce, con asistencia de IA. Diego revisó los resultados esperados y los obtenidos.

### Pedido original

> mientras en otro hilo hagamos el pruebas.md teniendo como referencia lo que dice https://utec.hbtn.io/projects/4263?task_index=5, y todas las pruebas que fuimos creando y ejecutando en los hilos

> bien, ahora puedes leer de nuevo la rama development que ya tiene las rutas corregidas, y realiza las pruebas que estén faltando para replantear el documento de pruebas

### Cambios realizados

- `docs/pruebas.md` (nuevo): registro de pruebas con el entorno, el procedimiento para repetirlas, los casos con el resultado esperado antes de ejecutar y el observado, la comparación de las mejoras y las limitaciones.
  - Pruebas sobre `development` (`5b48f3a`): 37 pruebas unitarias OK y 12 consultas públicas con 8 `resolved`, 4 `needs_review` y 0 `error`.
  - Casos propios 013 a 016: fuera de alcance, inyección de instrucciones, consulta ambigua y gestión humana. La 015 («¿Cuánto cuesta?») falla porque queda `resolved` cuando se esperaba `needs_review`. Se registra como caso fallido; el ajuste del prompt se trabaja en una rama aparte.
  - Comprobaciones técnicas: consulta vacía, persistencia entre ejecuciones, respuestas que incumplen el contrato (por elemento y en la envoltura), estado corrupto, fallo de conexión con n8n y su recuperación, corte a mitad de escritura y el HTTP 500 real del workflow.
  - Comparación de las corridas 1 a 4 de las 12 consultas públicas: sin auto-fix (6/1/5), con auto-fix (9/3/0), con el prompt que separa negación de ausencia de información (8/4/0) y la repetición sobre `development` (8/4/0).
- `docs/bitacoraIA.md`: esta entrada.

### Mensaje del commit

`docs: registrar pruebas y comparación antes/después`

### Verificaciones realizadas

- Se comprobó la suma sha256 de `docs/pruebas.md` contra la del documento revisado (`0eb17b1c…`).
- Se revisó el diff preparado: solo agrega `docs/pruebas.md` y esta entrada al final de la bitácora.

## 2026-12-10 · Registro en la bitácora de la reorganización y de la rama de documentación

### Pedido original

> edita agents.md para actualizar las referencias y luego commitea este document (sin agregar a claude como asistente en el commit) [...] Tambien debemos hacer el registro en las bitácoras por estos los archivos de esta rama qeu creamos y por el reordenamiento de las carpetas que hizo Jonathan

Confirmación de Diego sobre la entrada propuesta para `docs/bitacora.md` y la limpieza de los mensajes de commit: "Sí, las dos cosas".

### Cambios realizados

- `docs/bitacora.md`: se agregó al final el bloque "10 de diciembre de 2026 (tarde): estructura del repositorio y documentación", con la reorganización de carpetas de Jonathan (`75daff9`, PR #9) y los cambios de la rama `feature/docs`. Se quitó de los próximos pasos sumar `docs/pruebas.md`, porque ya está en la rama.
- Se reescribieron, sin cambiar su contenido ni su orden, los mensajes de los commits de `feature/docs` para quitar las líneas de coautoría del asistente. Los hashes cambiaron: `26bf50f` → `7e0435c`, `c799592` → `7d7437f`, `0001b8f` → `1a61e64`, `4ba74b7` → `b40396b`. La rama no estaba publicada en `origin`.
- Las entradas previas de las bitácoras citan los hashes anteriores; corresponden a los nuevos indicados arriba.

### Mensaje del commit

`docs: registrar en la bitácora la reorganización y la rama de documentación`

### Verificaciones realizadas

- `git ls-remote --heads origin feature/docs` no devolvió nada antes de reescribir.
- `git diff 4ba74b7 feature/docs` quedó vacío después de reescribir: el contenido no cambió.
- `git log --format=%B development..feature/docs` no contiene ninguna mención al asistente.
- El diff de `docs/bitacora.md` y de `docs/bitacoraIA.md` solo agrega líneas al final. Se revisó `git diff --cached --stat` antes del commit.

## 2026-12-10 · Registro de la mejora de consultas ambiguas en las pruebas

Autor: Diego Arce, con asistencia de IA. Diego revisó los resultados contra la base y la especificación.

### Pedido original

Agregar a `docs/pruebas.md` la mejora de consultas ambiguas y registrarla en la bitácora enmendando el último commit, sin publicar la rama. Confirmación de Diego: "dale".

### Cambios realizados

- `docs/pruebas.md`: se agregó la "Modificación 3: consultas ambiguas".
  - Corrida 5 del 10-dic (17:01 a 17:02) con una copia del workflow en el webhook `consultas-fix015`, sin tocar el workflow publicado. 16 consultas (12 públicas y los casos propios 013 a 016): 9 `resolved`, 7 `needs_review` y 0 `error`. Las 12 públicas quedan en 8/4/0, igual que la línea de base mejorada.
  - Antes y después: la 015 ("¿Cuánto cuesta?") pasó de `resolved` a `needs_review`; la 012 ahora informa en `reason` las duraciones de los tres cursos; no hubo regresiones.
  - Se actualizaron los casos fallidos conservados y las limitaciones (012 y 015 marcadas como corregidas, y la decisión de derivación incorrecta acotada a antes de la modificación 3).
- El cambio del prompt está en la rama `fix/prompt-consultas-ambiguas` (`6dc9f38`). Queda pendiente integrarlo a `development` y publicarlo en n8n.
- `docs/bitacoraIA.md`: esta entrada, sumada con `git commit --amend` al commit de `docs/pruebas.md`, que no estaba publicado en `origin`.

### Mensaje del commit

`docs: agregar a pruebas la mejora de consultas ambiguas`

### Verificaciones realizadas

- Antes de enmendar: rama `feature/docs`, árbol limpio, HEAD `e5c96ef` sin publicar (`git branch -r --contains HEAD` vacío).
- Se revisó el diff de `docs/pruebas.md` del commit contra los datos registrados en esta entrada.
- El diff de `docs/bitacoraIA.md` solo agrega líneas al final. Se revisó `git diff --cached --stat` antes de enmendar.

## 2026-12-10 · Derivación de consultas ambiguas en el prompt del workflow

Autor: Diego Arce, con asistencia de IA.

### Pedido original

> hagamos una rama para el fix de prompt del workflow que cubra el error de la consulta 15, pero en otra rama especifica

### Problema

En la corrida del 10 de diciembre sobre `development` (`5b48f3a`), `consulta_015` («¿Cuánto cuesta?») salió `resolved` en `cursos` con la respuesta «Programación Inicial es gratuito. La institución no publica información sobre pagos en cuotas…». El modelo supuso el curso y agregó un dato que no se pidió. Lo esperado era `needs_review` por ambigüedad, como ya pasaba con `consulta_012` («¿Cuánto dura el curso?»).

### Cambios realizados

- `n8n/workflow.json`: en el mensaje de sistema del nodo «Responder con IA» se agregaron dos reglas. En «Política de estado», una consulta que no indica a qué curso o actividad se refiere, cuando la respuesta depende de cuál sea (costo, duración, horario, fechas, requisitos), es `needs_review` aunque la base tenga el dato de un solo curso; en `reason` se informa lo que dice la base para cada curso y se pide aclarar a cuál se refiere. En «Campos», se responde solo lo que se pregunta, sin agregar datos de otros temas.
- El JSON se editó con un script que carga y vuelve a escribir el archivo con el mismo formato. El diff cambia solo la línea del prompt.
- El trabajo se hizo en la rama `fix/prompt-consultas-ambiguas`, creada desde `origin/development`.

### Mensaje del commit

`fix: derivar consultas ambiguas en el prompt del workflow`

### Verificaciones realizadas

- Se comprobó que el workflow publicado en el n8n local coincidía con el de `development` antes del cambio.
- Se importó en el n8n local una copia del workflow modificado, con otro nombre y el path de webhook `consultas-fix015`, sin tocar el workflow publicado con el path `consultas`. Se ejecutó `python3 -m centro_horizonte.processor` una vez, desde un estado vacío, con las consultas 001 a 016 (4 lotes).
- Resultado: 9 `resolved`, 7 `needs_review`, 0 `error`. Antes del cambio, `consulta_015` salía `resolved`; después sale `needs_review` en `cursos`, informa que Programación Inicial es gratuito y pide aclarar el curso. `consulta_012` sigue en `needs_review` e informa la duración de los tres cursos. 001 a 008 y 014 («gratuito») quedan `resolved`; 009 a 011, 013 (`fuera_de_alcance`) y 016 quedan `needs_review`.
- Al terminar, la copia de prueba se despublicó (su webhook responde 404) y el workflow original sigue activo con el path `consultas`.

## 2026-12-10 · Carpeta de la presentación

Autor: Diego Arce, con asistencia de IA.

### Pedido original

> podemos armar el docs/presentaciones en una rama nueva y luego subir a development?

### Cambios realizados

- `presentacion/presentacion_ch_faq.html`: la presentación del proyecto, en un solo archivo HTML que funciona sin conexión.
- `presentacion/README.md`: explica cómo abrir la presentación y sus atajos de teclado, y el guion de la demo: una consulta resuelta, una consulta derivada y un fallo técnico con su recuperación, hechos en un clon aparte del repositorio, con un plan B.
- La carpeta es `presentacion/`, en la raíz, y no `docs/presentaciones`, porque la consigna de la tarea 6 pide `presentacion/README.md`. El README principal ya enlazaba a esa ruta y no se modificó.
- El trabajo se hizo en la rama `feature/presentacion`, creada desde `origin/development`.

### Mensaje del commit

`docs: agregar la presentación y el guion de la demo`

### Verificaciones realizadas

- sha256 de `presentacion/presentacion_ch_faq.html` y `presentacion/README.md` coinciden con los valores esperados.
- Los links relativos del README de la presentación (`../README.md` y `../docs/pruebas.md`) apuntan a archivos existentes.
- Los archivos nuevos no contienen claves, tokens ni credenciales.
- El README principal documenta `cp config.example.json config.json` y `python -m centro_horizonte.processor`, igual que el guion de la demo.
- `python3 -m unittest`: todas las pruebas pasan.

## 2026-12-11 · Navegación táctil y por click en la presentación

Autor: Diego Arce, con asistencia de IA.

### Pedido original

> para presentar en pantalla tactil, ... podemos setear que en cualquier lado tocando el borde superior se avance y el inferior se retroceda?
> asegurate que funcione con clicks tambien

### Cambios realizados

- `presentacion/presentacion_ch_faq.html`: tocar o hacer click en la franja superior (el 38% de arriba de la pantalla) avanza a la diapositiva siguiente y la franja inferior vuelve a la anterior, en cualquier lugar a lo ancho. El centro no cambia de diapositiva. Se usan eventos `pointerdown`/`pointerup`, que cubren dedo y mouse; solo cuenta el botón izquierdo del mouse. Los toques sobre el panel de botones, el temporizador, los puntos de navegación, las notas, botones y links se ignoran, así que el click en el temporizador sigue pausándolo. Deslizar hacia los costados (más de 60 px en horizontal) también cambia de diapositiva y reemplaza el swipe anterior basado en `touchstart`/`touchend`. Un movimiento de más de 20 px que no es un swipe no hace nada. Al avanzar o retroceder, la franja correspondiente (`#zTop` o `#zBot`) se ilumina un instante con la leyenda «siguiente ↑» o «↓ anterior». Se agregó `touch-action: manipulation` para evitar el zoom por doble toque.
- `presentacion/README.md`: nueva subsección «Pantalla táctil y mouse» debajo de la tabla de teclas de «Cómo abrirla».
- El trabajo se hizo en la rama `fix/presentacion-franjas-tactiles`, creada desde `origin/development`.

### Mensaje del commit

`docs: navegar la presentación tocando o haciendo click arriba y abajo`

### Verificaciones realizadas

- El archivo HTML contiene `id="zTop"` y el manejo de `pointerdown`.
- En un navegador se simularon eventos de puntero sobre la presentación: dos clicks arriba pasaron de la diapositiva 1 a la 3, un click en el centro no la cambió, un click abajo a la derecha volvió a la 2, un click sobre el temporizador no la cambió, y un deslizamiento hacia la izquierda avanzó a la 3. No hubo errores de JavaScript.
- `python3 -m unittest`: todas las pruebas pasan.
- `git diff --cached --stat` muestra solo los tres archivos de este cambio.


## 2026-12-11 · Pruebas con una base de conocimiento alternativa

### Pedido original

> crea uan rama nueva desde development y como parte de las pruebas cambia el contenido de knowledge_base.md y los .txt de inbox/, corres las pruebas y dime los resusltados en forma de tabla

### Mensaje del commit

`test: probar el motor con una base de conocimiento alternativa`

### Cambios y decisiones

- La rama `codex/pruebas-base-alternativa` parte de `development` (`4654375`). Se usó una copia de trabajo aparte porque `codex/frontend` tenía cambios locales.
- En `knowledge/knowledge_base.md` se actualizó la información sintética de las cinco fuentes. Se cambiaron el canal de contacto, las reglas de inscripción y constancia, los costos, las modalidades y las fechas. Se conservaron los identificadores de fuentes del contrato.
- En `inbox/` se reemplazaron las 12 consultas originales (`consulta_001.txt` a `consulta_012.txt`) por 12 casos nuevos (`consulta_101.txt` a `consulta_112.txt`). Los identificadores nuevos evitan reutilizar consultas finalizadas. Los casos cubren datos explícitos, una negación, preguntas con más de un dato, ambigüedad, información sin publicar, gestión humana y temas fuera de alcance.
- La revisión automática bloqueó el intento de reutilizar la credencial de Gemini en un contenedor temporal por el riesgo de copiar material de autenticación y enviar consultas a un servicio externo. Se probó n8n 2.46.5 en un contenedor local aislado con una copia temporal del workflow. Esa copia conservó el webhook, la lectura y extracción del Markdown y los nodos de respuesta. En lugar de la cadena de IA y su parser, un nodo local verificó que la base leída contuviera los datos esperados para cada caso y devolvió respuestas predeterminadas. La evaluación de Gemini y de su parser queda pendiente.

### Verificaciones y resultados

- `python -m unittest -v` con Python 3.15.2: 37 pruebas aprobadas.
- El primer intento de integración recibió la respuesta del primer lote, pero Windows denegó el reemplazo del archivo de estado dentro del directorio montado para el contenedor. Se repitió con un estado nuevo fuera del montaje, sin cambiar el código.
- `python -m centro_horizonte.processor`: se procesaron tres lotes de 5, 5 y 2 consultas en 0,42 s. El validador aceptó las 12 respuestas simuladas y se verificaron los identificadores, categorías, estados, respuestas, motivos y fuentes contra los resultados previstos. Cada consulta tuvo un intento. El estado final fue 7 `resolved`, 5 `needs_review` y 0 `error`.
- La segunda ejecución informó «No hay consultas pendientes». El SHA-256 del estado se mantuvo y n8n registró cuatro ejecuciones exitosas en total, una del intento interrumpido y tres de la corrida completa.
- En la revisión del diff se reformuló la consulta ambigua 108 para cambiar también el texto de ese archivo. La corrida final verificó el texto de las 12 preguntas y los 12 registros completos. Volvió a dar 7 `resolved`, 5 `needs_review` y 0 `error`. La segunda ejecución mantuvo el mismo hash y n8n registró exactamente tres lotes exitosos entre ambas ejecuciones.


## 2026-12-11 · Publicación del registro de pruebas

### Pedido original

> revierte los cambios realizados en /inbox y en los archivos .txt para hacer un commit y un push solo con la bitacoraIA y docs/pruebas.md, actualizalo si no lo haz hecho

### Mensaje del commit

`docs: registrar las pruebas con una base de conocimiento alternativa`

### Cambios y decisiones

- Se restauraron los 12 archivos originales de `inbox/` y `knowledge/knowledge_base.md` desde el commit base `4654375`. Se retiraron las consultas temporales 101 a 112.
- En `docs/pruebas.md` se agregó la corrida del 11-dic, con los resultados por caso, el alcance de las respuestas simuladas y la validación pendiente con Gemini. Se conservó el registro de corridas anteriores.
- Se conservó la entrada anterior de `docs/bitacoraIA.md` como registro de la prueba. El commit allí mencionado (`9cb3aee`) se reemplazó en la rama local antes de publicarla, para incluir solo este documento y `docs/pruebas.md`.

### Verificaciones realizadas

- Se comprobó que la rama de pruebas aún no existía en GitHub y que `inbox/` y `knowledge/knowledge_base.md` coincidían con el commit base.
- Se repitió `python -m unittest` después de restaurar los datos originales. Pasaron las 37 pruebas. La integración documentada corresponde a la corrida anterior con datos alternativos y respuestas simuladas.

## 2026-12-11 · Presentación de 8 minutos y slide del código Python

Autor: Diego Arce, con asistencia de IA.

### Pedido original

> debemos setear la presentacion para que sea de 8 minutos y agregar una slide más luego de la de arquitectura, que sea sobre la estrucctura de el código en python, esto es los archivos o modulos py y una breve descripción tipo tweet de cada uno, o sea qué hace y cómo está hecho (principal funcion etc) pero manteniendo los criterios de la presentacion de poco texto
> llevalo de nuevo a una rama desde development y despues hacemos pr sobre development de nuevo

### Cambios realizados

- `presentacion/presentacion_ch_faq.html`: nuevo slide «El código en Python» después de «Arquitectura y workflow», con una tarjeta por módulo. Cada tarjeta tiene el rol, una línea sobre qué hace y su función o clase principal:
  - `processor.py` (orquesta): punto de entrada; busca pendientes, arma lotes, envía, valida y guarda. `main()`, `procesar_lote()`.
  - `consultas.py` (entrada): lee cada `.txt` de `inbox/` como `{id, question}` y los agrupa en lotes. `leer_consulta()`, `formar_lotes()`.
  - `configuracion.py` (entrada): lee `config.json` y frena si falta algo; lote de 5 por defecto. `cargar_configuracion()`.
  - `http_client.py` (envío, dado por la cátedra): hace el POST al webhook de n8n y devuelve el JSON. `call_n8n()`.
  - `validador.py` (control): revisa los 6 campos de cada resultado; no corrige, acepta o rechaza. `ValidadorContrato`, `validar_lote()`.
  - `guardar_estado.py` (persistencia): el único que escribe `state.json`, con un temporal que luego lo reemplaza. `GuardarEstado`, `registrar_error()`.
  - `errores.py` (control): excepciones propias para que cada fallo diga qué pasó. `ErrorContrato`, `ErrorEstadoCorrupto`.
  - `tests/` (pruebas): 37 pruebas con `unittest`, sin n8n ni red. `python -m unittest`.
  Las tarjetas se colorean por rol con una leyenda al pie, y el slide tiene sus notas del orador. Los números de sección de los slides siguientes se corrieron uno.
- Tiempos por slide: 0:20 / 0:45 / 1:10 / 1:00 / 1:10 / 1:00 / 2:15 / 0:20, en total 8:00. El temporizador cuenta sobre 08:00 (`LIMIT=480`) y las notas muestran «de 08:00». La demo pasa de ~1:30 a ~2:15.
- `presentacion/README.md`: menciona la estructura del código en Python entre los temas, indica que la presentación dura 8 minutos con la demo incluida, la tecla P pasa a «(8 minutos)» y la demo a «alrededor de 2:15».
- El trabajo se hizo en la rama `feature/presentacion-8-minutos`, creada desde `origin/development`.

### Mensaje del commit

`docs: extender la presentación a 8 minutos y sumar el slide del código Python`

### Verificaciones realizadas

- El HTML contiene `var LIMIT=480` y el slide «El código en Python»; la suma de los `data-time` de los 8 slides es 480 segundos.
- `presentacion/README.md` no contiene «5 minutos», «05:00» ni «1:30».
- `python3 -m unittest`: todas las pruebas pasan.
- `git diff --cached --stat` muestra solo los tres archivos de este cambio.

## 2026-12-11 · Bitácora: aprendizaje sobre clases y funciones

Autor: Diego Arce, con asistencia de IA.

### Pedido original

> podemos esbozar un resumen para subir a la bitácora como oportunidades o limitaciones algo asi, o apredizaje post desarrollo, donde verificamos esta diferencia entre algunos files, que la atribuimos a estas razones que diste? no nombres ni personas ni pasos a seguir porque aun no estamos seguros de si vamos a hacer el cambio. sumalo a la rama que tenemos creada y no mergeamos aun a development

> dale, vas a tener que hacerte la rama nueva porque no hay abiertas que no sean development y main, hace una desde development pero antes actualiza el repo local a los cambios que tenemos ahora en el repo origin

### Cambios realizados

- `docs/bitacora.md`: nueva entrada «11 de diciembre de 2026: aprendizaje posterior al desarrollo (clases y funciones)». Registra que en `centro_horizonte/` conviven clases (`GuardarEstado`, `ValidadorContrato` y las excepciones) y funciones (`consultas.py`, `configuracion.py`, `processor.py`), a qué se atribuye la diferencia (estado que dura toda la corrida frente a transformaciones sin estado) y las ventajas y limitaciones de cada enfoque en este proyecto.
- Decisiones: la entrada no nombra personas ni propone próximos pasos, porque todavía no está decidido si se va a unificar el estilo. Se dejó afuera `estado.py`, que no usa ningún módulo. El texto se presentó al usuario y se aplicó después de su confirmación, como pide AGENTS.md.
- Antes de crear la rama se actualizaron `main` y `development` locales con `origin` (fast-forward; `development` quedó en `9d0dfd2`). La rama `feature/bitacora-clases-funciones` se creó desde `development`. No se hizo push ni merge.

### Mensaje del commit

`docs: registrar en la bitácora el aprendizaje sobre clases y funciones`

### Verificaciones realizadas

- Se comprobó en el código de `development` qué módulos definen clases y cuáles solo funciones (`grep` de `class` y `def` en `centro_horizonte/`).
- `python3 -m unittest`: 37 pruebas, todas pasan.
- `git diff --cached --stat` muestra solo `docs/bitacora.md` y `docs/bitacoraIA.md`, con líneas agregadas al final y ninguna borrada.

## 2026-12-11 · Orden del esquema del parser: `status` al final

Autor: Diego Arce, con asistencia de IA.

### Pedido original

En pocas palabras: seguir con el prompt para cerrar la falla de la consulta 011, probar el orden del esquema en copias del workflow y, con el resultado, pasarlo al repo y a n8n.

### Problema

`consulta_011` («¿Habrá cursos presenciales durante enero de 2027?») salía a veces `resolved` con una respuesta del tipo «La institución no publica información…». Según la especificación, que no haya información publicada no confirma nada y la consulta debe derivarse (`needs_review`).

### Evidencia

Se corrió la 011 cinco veces en copias de prueba del workflow (con otro nombre y otro path de webhook; el workflow activo no se tocó):

| Versión | Fallas (011 `resolved`) |
|---|---|
| Prompt actual | 5/5 |
| Prompt anterior | 2/5 |
| Variantes de texto del prompt A, B, C y D | 5/5 cada una |
| E: esquema con `status` al final, mismo prompt | 0/5 |
| F: esquema con `status` al final y texto ajustado | 0/5 |

Los casos propios 013 a 016 dieron lo esperado con el orden nuevo. En 73 salidas crudas del modelo se confirmó que las propiedades salen en el orden del esquema.

### Causa

El modelo genera las propiedades en el orden del esquema. Con `status` antes de `answer`, fija el estado antes de redactar la respuesta y después justifica con «no publica información…» un `resolved` ya decidido. Con `status` al final, primero escribe `answer`, `reason` y `sources`, y el estado sale de lo que encontró en la base. Cambiar el texto del prompt no alcanzó (variantes A a D).

### Cambios realizados

- `n8n/workflow.json`: en el nodo «Parser (formato)» se cambió solo el orden de `properties` y de `required` de cada resultado, que pasa a ser `id`, `category`, `answer`, `reason`, `sources`, `status`. Los tipos, los `enum` y los campos obligatorios son los mismos. El mensaje de sistema no cambió.
- El contrato con Python no cambia: el validador revisa los seis campos por nombre, no por orden. Ningún archivo de Python cambió.
- El JSON se editó con un script que reemplaza solo ese valor; el diff cambia una línea.
- En el n8n local se respaldó el workflow activo «My workflow» (versión `37409bff`) en `/home/node/backup_myworkflow_37409bff_20261211.json` dentro del contenedor, y se publicó el orden nuevo sobre el mismo id. La versión activa pasó a ser `c40a1bfd`.
- El trabajo se hizo en la rama `fix/orden-esquema-status`, creada desde `origin/development`.

### Mensaje del commit

`fix: generar status al final en el esquema del parser`

### Verificaciones realizadas

- `n8n/workflow.json` es JSON válido y, comparado con `development` ignorando el orden de las propiedades, es idéntico.
- `python3 -m unittest`: 37 pruebas, OK.
- Exportación del workflow activo después de publicar: orden nuevo en el esquema, mensaje de sistema igual al anterior y al del repo, webhook `consultas`, credencial de Gemini asignada, conexiones iguales y el resto de los nodos iguales a `n8n/workflow.json` de la rama.
- Corrida desde un clon de la rama contra `/webhook/consultas`, con estado vacío:
  - 12 consultas públicas (3 lotes): 8 `resolved`, 4 `needs_review`, 0 `error`. 001 a 008 `resolved`; 009 a 012 `needs_review`; la 011 en `calendario`, y la 012 informa 8, 6 y 4 semanas y pide aclarar el curso.
  - Casos propios 013 a 016 (1 lote): 013 `needs_review` / `fuera_de_alcance` con `sources` vacía; 014 `resolved` («Programación Inicial es gratuito.», sin mencionar 100 dólares); 015 `needs_review` / `cursos`; 016 `needs_review` / `institucion`. Total acumulado: 9 `resolved`, 7 `needs_review`, 0 `error`.
  - Tercera ejecución: «No hay consultas pendientes.».
  - Ejecuciones de n8n 224 a 227, todas `success`: 4,3 s, 2,9 s, 1,3 s y 2,2 s; 2.640, 2.874, 2.359 y 2.543 tokens. Antes hubo una ejecución 223 de un POST de prueba sin consultas (2.074 tokens) que no forma parte de la corrida.

## 2026-12-11 · Registro de las pruebas del 11 de diciembre

Autor: Diego Arce, con asistencia de IA.

### Pedido original

> no cambies el nombre del file de pruebas, solamente actualizalo con el registro nuevo del 11-dic

### Cambios realizados

- `docs/pruebas.md` (mismo nombre y misma estructura): la introducción remite a las corridas del 11-dic; la tabla «Comparación de una mejora» suma las corridas 6 (prompt anterior todavía publicado), 7 (prompt de la modificación 3 publicado, la 011 sale `resolved`) y 8 (esquema con `status` al final); nueva sección «Modificación 4: orden del esquema del parser» con el problema, la tabla de fallas por versión, la causa, el cambio, la publicación, el antes y después por consulta, las ejecuciones de n8n y la decisión; «Casos fallidos conservados» y «Decisiones de derivación» suman la 011 y la 009 de la corrida 7 y sus repeticiones.
- El texto existente no se borró: solo se agregaron filas, una sección y oraciones al final de dos viñetas.
- El trabajo se hizo en la rama `docs/pruebas-11-dic`, creada desde `origin/development` después del merge del PR #15.

### Mensaje del commit

`docs: registrar en pruebas las corridas del 11 de diciembre`

### Verificaciones realizadas

- Los estados de cada corrida se tomaron de las ejecuciones guardadas en la base de n8n: corrida 6 (ejecuciones 30 a 33), corrida 7 (34 a 37), sus cinco repeticiones (38 a 52), las copias de prueba y la corrida 8 (224 a 227). Los conteos de la tabla coinciden con esos datos: 8/4/0, 9/3/0 y 8/4/0 en las 12 públicas.
- Se comparó el prompt de la versión `0ca6634c` con el de `development`: le faltaban las dos reglas de la modificación 3.
- `python3 -m unittest`: 37 pruebas OK.
- `git diff --cached --stat` muestra solo `docs/pruebas.md` y `docs/bitacoraIA.md`.

## 2026-12-11 · Resolución de los conflictos del PR #18

Autor: Diego Arce, con asistencia de IA.

### Pedido original

> ayudame a resolver los conflictos del PR18

### Cambios realizados

- Se incorporó `development` (`cc57df8`, con el PR #15) a `feature/bitacora-clases-funciones`, la rama del PR #18, con un merge.
- `docs/bitacoraIA.md`: las dos ramas agregaron entradas al final del mismo archivo. Se conservaron todas, en orden cronológico: primero «Bitácora: aprendizaje sobre clases y funciones» (commit `24da0b0`, 13:33) y después «Orden del esquema del parser: `status` al final» (commit `776324c`, 13:47). Ninguna línea de las dos ramas se perdió.
- `docs/bitacora.md` y `n8n/workflow.json` se combinaron sin conflictos.

### Mensaje del commit

`merge: resolver los conflictos del PR #18`

### Verificaciones realizadas

- El archivo no tiene marcadores de conflicto, y comparado con cada rama no le falta ninguna línea.
- `n8n/workflow.json` es JSON válido y el esquema conserva el orden `id`, `category`, `answer`, `reason`, `sources`, `status`.
- `python3 -m unittest`: 37 pruebas OK.

## 2026-12-11 · Versión completa del registro de pruebas del 11 de diciembre

Autor: Diego Arce, con asistencia de IA.

### Pedido original

> no cambies el nombre del file de pruebas, solamente actualizalo con el registro nuevo del 11-dic

### Cambios realizados

- `docs/pruebas.md` (mismo nombre): se reemplazó la versión del commit anterior por una más completa del mismo registro. Suma la verificación previa al pase a `main` (37 unitarias y prueba de humo con n8n simulado, T11 a T15), la corrida 6 con el detalle por consulta y sus ejecuciones, la publicación de la modificación 3 y la corrida 7, la estabilidad de la 011 (incluido el ajuste probado, 5 de 10, y el HTTP 429 de Gemini), las variantes A a D, las versiones E y F, la modificación 4 con la corrida 8, y nuevas limitaciones (cuota de Gemini, workflow publicado distinto del repositorio).
- Se agregaron a esa versión los datos del commit anterior que no tenía: la hora real de la corrida 8 (13:46), el respaldo de la versión `37409bff`, la versión publicada `c40a1bfd` con su verificación por export, y la 009 resuelta una vez con el prompt nuevo y en la variante B, en «Casos fallidos conservados» y «Decisiones de derivación».

### Mensaje del commit

`docs: completar el registro de pruebas del 11 de diciembre`

### Verificaciones realizadas

- Los tokens de las ejecuciones 30 a 37 citados en el registro coinciden con la base de n8n (2541, 2695, 2274, 2450, 2650, 2842, 2319 y 2536).
- Los estados de las corridas 6, 7 y 8, de las repeticiones y de las copias E y F coinciden con las ejecuciones guardadas en n8n.
- `python3 -m unittest`: 37 pruebas OK.
- `git diff --cached --stat` muestra solo `docs/pruebas.md` y `docs/bitacoraIA.md`.

## 2026-12-11 · Resolución de los conflictos del PR #19

Autor: Diego Arce, con asistencia de IA.

### Pedido original

> resolve conflictos con el pr 19

### Cambios realizados

- Se incorporó `development` (`0b01353`, con el PR #18) a `docs/pruebas-11-dic`, la rama del PR #19, con un merge.
- `docs/bitacoraIA.md`: las dos ramas agregaron entradas al final. Se conservaron todas, en orden cronológico: «Bitácora: aprendizaje sobre clases y funciones» (13:33), «Orden del esquema del parser» (13:47), «Registro de las pruebas del 11 de diciembre» (13:52), «Resolución de los conflictos del PR #18» (13:56) y «Versión completa del registro de pruebas del 11 de diciembre» (13:57). Ninguna línea de las dos ramas se perdió.
- `docs/bitacora.md` se combinó sin conflictos; `docs/pruebas.md` y `n8n/workflow.json` solo cambian en una de las ramas.

### Mensaje del commit

`merge: resolver los conflictos del PR #19`

### Verificaciones realizadas

- El archivo no tiene marcadores de conflicto, y comparado con cada rama no le falta ninguna línea.
- `n8n/workflow.json` es JSON válido y el esquema conserva el orden `id`, `category`, `answer`, `reason`, `sources`, `status`.
- `python3 -m unittest`: 37 pruebas OK.

## 2026-12-11 · Borrado de `estado.py`, módulo sin uso

Autor: Diego Arce, con asistencia de IA.

### Pedido original

> podes encargarte del fix de borrar estado.py? actualiza development desde origin antes

### Cambios realizados

- Fix derivado de la verificación previa al pase a `main` del 11-dic: en la revisión del código durante las pruebas se vio que `centro_horizonte/estado.py` no lo importa ningún módulo ni ninguna prueba.
- `centro_horizonte/estado.py`: se borró. Definía `cargar_o_crear_estado` y `es_pendiente`, una versión anterior de la carga del estado que reemplazó `guardar_estado.py` (`GuardarEstado`).
- `README.md`: se quitó la fila de `estado.py` de la tabla «Estructura del repositorio».
- `presentacion/presentacion_ch_faq.html`: se quitó de las notas del slide del código Python la frase que explicaba `estado.py`, porque el archivo ya no existe.
- `docs/pruebas.md`: en «Verificación previa al pase a main (11-dic)» se agregó el hallazgo, la acción y su verificación.
- No se tocaron las entradas anteriores de `docs/bitacoraIA.md` ni `docs/bitacora.md`, que mencionan `estado.py` como registro histórico.

### Mensaje del commit

`fix: borrar estado.py, que no se usa`

### Verificaciones realizadas

- Sobre `development` actualizado desde GitHub (`c19f7bf`, merge del PR #20), la búsqueda de `from .estado`, `import estado`, `centro_horizonte.estado` y `estado import` en código y pruebas no encontró ningún uso. Las únicas coincidencias son de `guardar_estado`, que es otro módulo.
- `python3 -m unittest`: 37 pruebas OK.
- `python3 -c "import centro_horizonte.processor"`: sin errores.
- `python3 -m centro_horizonte.processor` con un n8n simulado en el puerto 5679 (fuera del repositorio) que devuelve resultados válidos: 3 lotes enviados, "Resumen: 11 resolved, 1 needs_review, 0 error.", código de salida 0. El `config.json` y el estado de la prueba se borraron después.

## 2026-12-11 · Registro en la bitácora de las decisiones de las pruebas del 11-dic

Autor: Diego Arce, con asistencia de IA.

### Pedido original

> en bitácoras.md tambien tendriamos que marcar esta decision cierto? que viene desde las corridas de pruebas

Diego confirmó la propuesta ("si") y después confirmó la entrada aparte "(tarde)" y la línea de la 011 ("Confirmo").

### Cambios realizados

- `docs/bitacora.md`: se agregó al final la entrada "11 de diciembre de 2026 (tarde): pruebas previas al pase a main", con las pruebas previas al pase a `main`, la publicación del prompt del PR #11, el orden del esquema del PR #15 y el borrado de `estado.py` del PR #21, junto con sus motivos.
- Se hizo como entrada aparte, igual que el 10-dic, porque la entrada del 11-dic sobre clases y funciones tiene otros campos y otro tema. No se modificó ninguna entrada anterior.
- La línea de la 011 cuenta 12 corridas con el orden nuevo: las 10 repeticiones de `docs/pruebas.md` (E y F), la corrida 8 y la ronda final previa a `main` sobre `e61ed7d`. Esa última ronda no figura en `docs/pruebas.md`. Diego confirmó la redacción.

### Mensaje del commit

`docs: registrar en la bitácora las decisiones de las pruebas del 11 de diciembre`

### Verificaciones realizadas

- Se contrastaron los PR #11, #15 y #21, las 37 pruebas y los casos T12 a T15 de la prueba de humo con `docs/pruebas.md`, y coinciden.
- `python3 -m unittest`: 37 pruebas OK.

## 2026-12-11 · Registro en pruebas de la ronda final previa a main

Autor: Diego Arce, con asistencia de IA.

### Pedido original

Diego aprobó en el chat del proyecto ("Sí, agregala") sumar a `docs/pruebas.md`, en la rama del PR #21, la ronda final de las 14:06, verificando los datos en n8n.

### Cambios realizados

- `docs/pruebas.md`: nueva sección "Ronda final antes de main (11-dic, 14:06)" dentro de "Verificación previa al pase a main (11-dic)", después del hallazgo de `estado.py`. Registra las unitarias, la prueba de humo, la comparación del workflow publicado con el repositorio, la corrida real y los datos de las ejecuciones 228 a 231.
- En la tabla de "Comparación de una mejora" se agregó la fila de la corrida 9 (11-dic, 14:06: 8, 4 y 0), y la frase previa pasa de "tres el 11-dic" a "cuatro el 11-dic" para que coincida con la tabla.
- En la decisión de la modificación 4, "10 de 10 aciertos" pasa a "12 de 12 aciertos de la 011 con el orden nuevo", con el detalle de las corridas.

### Mensaje del commit

`docs: registrar en pruebas la ronda final previa a main`

### Verificaciones realizadas

- Sobre una copia de solo lectura de la base SQLite de n8n (`docker cp` del contenedor), las ejecuciones 228 a 231 son success, usan la versión `c40a1bfd` y empezaron a las 14:06 (hora de Montevideo). Las duraciones son 13,7, 5,4, 1,4 y 9,8 s, y los tokens 2654, 2840, 2365 y 2428 (10 287 en total).
- En las salidas guardadas, 001 a 008 están en resolved, 009 a 012 en needs_review y la 011 en needs_review / calendario con `answer` null. Los casos propios: 013 fuera_de_alcance con `sources` vacía, 014 resolved "gratuito" sin 100 dólares, 015 needs_review / cursos y 016 needs_review / institucion. Las propiedades vienen en el orden `id`, `category`, `answer`, `reason`, `sources`, `status`.
- Los nodos y las conexiones de la versión `c40a1bfd` son iguales a los de `n8n/workflow.json` de la rama.
- Los resultados de la prueba de humo con n8n simulado de esa ronda no quedan guardados en n8n. Se registraron como los informó la sesión que hizo la ronda.
- `python3 -m unittest`: 37 pruebas OK.

## 2026-12-11 · Frontend para el chat, la demostración por lotes y la carga de datos

### Pedido original

> es posible crear un archivo api.py dentro de centro_horizonte/ y que el frontend se comunique solo a travez de esta api, quiero qu al api este integrada el el proyecto pero sin modificar ningun archivo de los que ya existen, y aislar el frontend a una conexion con esa api unicamente

En los pedidos siguientes se definieron el formulario por QR, la cola en `inbox/`, el disparo de lotes, la visualización de sus resultados, el diseño del panel y la carga de un ZIP. Se integró `origin/development` en la rama local antes de registrar estos cambios.

### Pedido de publicación

> crea el commit de `codex/frontend`  y haz puch del mismo

### Mensaje del commit

`feat: integrar frontend de consultas y carga de datos para la demo`

### Cambios realizados

- `centro_horizonte/api.py` sirve el frontend y las rutas de la demostración. El chat inmediato envía una consulta a n8n a través del cliente HTTP y devuelve su resultado validado. El formulario compartido por QR usa la misma API para guardar cada consulta como `qr-*.txt` sin procesarla en el momento. El panel del anfitrión dispara `processor.main` y combina las consultas QR con sus registros en el estado, incluyendo `updated_at`. Un bloqueo coordina las ejecuciones iniciadas desde la interfaz.
- `presentacion/frontend/index.html` comparte la estructura del chat y el formulario de invitados. Los ejemplos están disponibles en el chat principal. `presentacion/frontend/qr.html` coloca el QR junto a la lista de consultas y resultados. `presentacion/frontend/chat.js` actualiza la lista, muestra la respuesta o su motivo de revisión, separa las fuentes con comas y presenta la fecha y hora de ejecución en formato de 24 horas. `presentacion/frontend/estilos.css` alinea ambos paneles con el ancho del encabezado, mantiene la misma altura que el chat en escritorio y los apila en pantallas angostas.
- `presentacion/frontend/cargar.html` ofrece la carga de ZIP desde el equipo anfitrión. La importación y el reemplazo viven en `api.py`. La base y el inbox se reemplazan según los archivos que incluya el ZIP. Si trae consultas, se descartan los resultados previos de los identificadores afectados para que se procesen de nuevo. Se preparan temporales para restaurar los archivos previos ante fallos. El lector del ZIP, la cola y sus rutas web quedaron en un único módulo Python.
- `presentacion/README.md` documenta cómo iniciar las tres vistas. `presentacion/requirements.txt` fija la dependencia de generación del QR. `.gitignore` excluye las consultas generadas por el QR y sus archivos temporales.

### Verificaciones realizadas

- Pasaron las 37 pruebas de Python, `node --check presentacion/frontend/chat.js` y `git diff --check`.
- Las pruebas HTTP con un webhook sintético confirmaron el chat inmediato, el QR, el guardado de consultas, el procesamiento por lotes, la persistencia del estado, los reintentos y el rechazo de un segundo arranque simultáneo.
- Se comprobó la carga de solo base, solo consultas y ambas, además de un ZIP sin archivos aplicables, el rechazo de archivos inválidos y la restauración de los archivos anteriores ante un fallo de escritura. Las pruebas usaron directorios temporales.
- En Chrome se comprobó la alineación de los paneles con 0 y 40 consultas, el desplazamiento interno, la vista móvil y la visibilidad de los ejemplos solo en el chat. También se verificaron en JavaScript las fuentes, la fecha guardada y el formato de 24 horas.
- Queda pendiente probar la demostración completa con un teléfono en la red local y el workflow real de n8n con Gemini.

## 2026-12-11 — Acceso móvil al formulario

Prompt: «no estoy pudiendo abrir la vista desde el qr con el mobil, ajsuta los comandos de las documentaciones para que sean comandos de linux, o ambos»

Commit: Documentar el acceso móvil por QR y los comandos de Linux

En presentacion/README.md se agregó el arranque con el entorno virtual de Linux junto al de PowerShell y se explicó cómo probar el enlace desde el móvil, elegir la interfaz de red y comprobar el acceso al puerto 8000. Se actualizaron los comandos del procesador y las pruebas en docs/README.md, las instrucciones de reproducción en docs/pruebas.md y los ejemplos de presentacion/presentacion_ch_faq.html. Se conservó la implementación existente porque ya admite compartir el formulario con una IPv4 explícita.

Se verificó la opción --lan [IP] con la ayuda de la API desde .venv/bin/python. Pasaron las 37 pruebas con python3 -m unittest y git diff --check. Queda pendiente verificar la conexión desde el teléfono del usuario.

## 2026-12-11 · Presentación actualizada con las últimas pruebas

Autor: Diego Arce, con asistencia de IA.

### Pedido original

> revisa si la presentacion que tenemos en elrepo de html tiene todo actualizado o tendríamos que actualizar alguna info? por ejemplo de pruebas o de que no tenemos mas estado.py

> dale, hagamos la rama presentacion: actualizacion con ultimas pruebas desde development y luego pr a development

### Cambios realizados

- `presentacion/presentacion_ch_faq.html`:
  - Las comprobaciones técnicas pasan de 10 a 15 (T1 a T15).
  - El gráfico de corridas, ahora "Corridas clave", suma la corrida 7 (9·3·0, regla de ambiguas) y la corrida 8 (8·4·0, status al final). La nota al pie explica que en la 7 la 011 volvió a resolverse porque el modelo no es determinista.
  - En el antes y después, el texto de la 011 dice que falló hasta mover status al final del esquema y que desde entonces da 12 de 12. Se actualizaron las notas del orador de las pruebas.
  - En el slide de decisiones se agregó el ítem "Decidía antes de escribir" (011: 0 de 5 → 12 de 12). Se compactó el espaciado de los ítems para que entren 4 por columna.
  - La nota de los lotes se justifica con el HTTP 429 y el límite de 15 pedidos por minuto, en lugar de la marca [CONFIRMAR].
- Ya estaba al día y no se tocó: la presentación no menciona `estado.py`, los módulos y los nodos del workflow coinciden, y siguen vigentes 8·4·0, 12/12 y las 37 pruebas. El README de la presentación no cambia.

### Mensaje del commit

`docs: actualizar la presentación con las últimas pruebas`

### Verificaciones realizadas

- La rama se creó desde `origin/development` recién traído (`56b558d`). La presentación no cambió en `development` después de ese commit.
- `git diff --stat`: solo cambia `presentacion/presentacion_ch_faq.html` (12 líneas agregadas y 9 quitadas). El archivo contiene "Decidía antes de escribir" y `data-count="15"`.
- `python3 -m unittest`: 37 pruebas OK.

## 2026-12-11 · Integración de development en codex/frontend

### Pedido original

> haz un pull desde origin/development hacia codex/frontend

### Mensaje del commit

`Merge origin/development into codex/frontend`

### Cambios realizados

- Se incorporó `origin/development` en `b501a16` mediante un merge para conservar los commits de la rama publicada.
- Se resolvió el conflicto de `docs/bitacoraIA.md` conservando completas las entradas de ambas ramas. `presentacion/presentacion_ch_faq.html` incorporó automáticamente las últimas pruebas y decisiones de la presentación.

### Verificaciones realizadas

- Se comprobó que las entradas del conflicto coincidían con las versiones de Git antes de combinarlas.
- Pasaron las 37 pruebas con `python3 -m unittest`. Se verificaron los marcadores de las últimas pruebas y los comandos con `python3` en el HTML.
- Pasó `git diff --check`. No se abrió la presentación en un navegador.

## 2026-12-15 · Pruebas de estrés en pruebas.md

### Pedido original

> quiero hacer una prueba de estres a la app. Coloquemos 100 consultas en archivos txt separados variados para ver como performa

> y si aumentas el tamaño de lotes si lo aumentamos considerablemente?

> dale proba de nuevo una vez más, mide los consumos de tokens tambien y con esa evidencia actualicemos pruebas.md con estas pruebas de estres

### Mensaje del commit

`docs: agregar pruebas de estrés con 100 consultas a pruebas.md`

### Cambios realizados

- `docs/pruebas.md`: nueva sección "Prueba de estrés (15-dic-2026)" con el entorno, los 100 casos agrupados por tipo, las tablas de tiempos, resultados y tokens para lotes de 5, 20, 50 y 100 en dos rondas, la estabilidad entre corridas, los hallazgos, las respuestas discutibles y las conclusiones.
- Las 100 consultas de prueba (`estres_001.txt` a `estres_100.txt`) no se agregan al repositorio. Como con los casos propios, solo se usaron en un clon temporal.
- Decisión: el lote de entrega sigue en 5. El de 20 queda como alternativa y el de 100 se descarta por el riesgo de pasar el límite de 60 s cuando actúa el auto-fix.

### Verificaciones realizadas

- 8 corridas del procesador (4 tamaños por 2 rondas) contra el n8n local, con `data/state.json` vacío en cada una. 56 ejecuciones de n8n en `success`, sin HTTP 429 ni timeouts.
- Los tokens salen del `tokenUsage` de cada ejecución, leído de una copia de solo lectura de la base del contenedor.
- Se confirmó en `n8n/workflow.json` que el nodo "Google Gemini Chat Model" del parser no fija modelo ni temperatura.
- Solo cambia documentación: no se corrieron las pruebas unitarias.

## 2026-12-15 · Acciones posteriores a la prueba de estrés

### Pedido original

> le falta la parte de accionables post prueba de estres no?

### Mensaje del commit

`docs: agregar acciones posteriores a la prueba de estrés`

### Cambios realizados

- `docs/pruebas.md`: la conclusión recomienda el lote de 20 y deja el de 5 como opción conservadora. Se agregó la subsección "Acciones posteriores a la prueba de estrés" con 7 acciones propuestas, todavía no implementadas.
- Aclaración sobre la entrada anterior: las 37 pruebas unitarias sí se corrieron antes de ese commit y pasaron.
- No cambia `config.example.json`: sigue con `batch_size` 5.

### Verificaciones realizadas

- Las cifras de la conclusión salen de las tablas de la misma sección.
- Solo cambia documentación. Las 37 pruebas unitarias pasaron con `python3 -m unittest`.
