# Sistema inteligente de gestión de consultas — starter

Este paquete prepara el entorno de trabajo del Centro Horizonte, una institución ficticia. El equipo construirá el procesador Python y el workflow de n8n que utiliza Gemini para responder consultas con evidencia o derivarlas a revisión humana.

## Por dónde empezar

1. Consulten la consigna oficial y las tareas del proyecto en la plataforma.
2. Consulten los [criterios de evaluación](criterios_evaluacion.md).
3. Comiencen con las tareas de la plataforma y registren las decisiones del equipo. En «Preparar y verificar el entorno», sigan la [guía de inicio](guia_de_inicio.md).
4. Durante el diseño, la implementación y las pruebas, consulten la [especificación técnica](especificacion_tecnica.md).

La plataforma presenta el proyecto y sus tareas. La especificación define el intercambio de datos y los estados; la guía explica cómo preparar y comprobar las herramientas. Este README se actualizará para explicar cómo funciona y cómo se reproduce la solución del equipo.

## Qué incluye el paquete

| Archivo o carpeta | Función |
|---|---|
| `compose.yaml` | Instancia local de n8n con versión fijada y volumen persistente |
| `knowledge/knowledge_base.md` | Documentación sintética del Centro Horizonte |
| `inbox/consulta_*.txt` | Doce consultas públicas de entrada |
| `processor.py` | Punto de entrada para enviar consultas pendientes |
| `http_client.py` | Función `call_n8n` para el transporte HTTP |
| `config.example.json` | Configuración local de ejemplo, sin claves |
| `data/.gitkeep` | Carpeta para los archivos de ejecución locales |
| `plantillas/` | Modelos vacíos de diseño, bitácora y pruebas |
| `guia_de_inicio.md` | Preparación, verificaciones del entorno y diagnóstico |
| `especificacion_tecnica.md` | Contrato JSON y política de estados requeridos para implementar y probar |
| `criterios_evaluacion.md` | Rúbrica pública y evidencias evaluadas |

Pueden usar las plantillas de `plantillas/` para crear los documentos de `docs/` al comenzar el primer hito. Si ya escribieron sus documentos, conserven ese trabajo. Las plantillas no son evidencias de trabajo hasta que el equipo las complete.

## Ejecutar el procesador

Usen Python 3.11 o posterior. Si todavía no tienen `config.json`, abran PowerShell en la raíz del repositorio y copien el ejemplo.

```powershell
Copy-Item config.example.json config.json
```

En `config.json`, `webhook_url` indica la URL del Webhook, `inbox_dir` indica la carpeta de consultas y `state_file` indica el JSON de estado. Las rutas relativas se interpretan desde la carpeta de `config.json`. `batch_size` indica cuántas consultas como máximo entran en un lote. Si se omite, se usa `5`.

Cuando el workflow esté activo y el Webhook configurado, ejecuten desde la raíz del repositorio. Para instalar e iniciar n8n, consulten la [guía de inicio](guia_de_inicio.md).

```powershell
python processor.py
```

El procesador crea el estado vacío si falta el archivo. Envía las consultas nuevas y las que figuran en `error`, y omite las que figuran en `resolved` o `needs_review`. Un archivo de estado inválido detiene el envío y se conserva para su revisión.

Cada lote se envía como un POST con `{"queries": [...]}`. El Webhook debe devolver un objeto `{"results": [...]}`. Los elementos de ambas listas siguen el [contrato individual](especificacion_tecnica.md). En esta etapa el procesador muestra en consola el JSON devuelto por cada lote. La validación de las respuestas, el registro de errores del Webhook y la escritura de resultados en el estado corresponden a la integración de Diego.

## Documentación de la solución del equipo

Durante el proyecto, reemplacen esta sección con información concreta:

- Nombre del equipo e integrantes.
- Qué construyeron y cómo recorre el sistema una consulta.
- Cómo configurar e importar el workflow, seleccionar la credencial y ejecutar el procesador desde una copia limpia. Pueden enlazar la guía común para la instalación.
- Cómo reproducir las pruebas y dónde consultar sus evidencias.
- Decisiones, resultados y limitaciones, con enlaces a `docs/diseno.md`, `docs/bitacora.md` y `docs/pruebas.md`.
- Presentación y demostración en `presentacion/README.md`.

Antes de entregar, el README debe describir su solución y contener comandos que hayan comprobado.
