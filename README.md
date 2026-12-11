# Centro Horizonte FAQ Engine

Motor que responde automáticamente las consultas que recibe el Centro Horizonte (una institución educativa ficticia) usando **solo** su documentación oficial. Si la documentación alcanza, devuelve una respuesta con las fuentes citadas. Si no alcanza, la consulta es ambigua o está fuera de tema, la marca para que la revise una persona y explica por qué.

Proyecto final del certificado en IA de UTEC. Equipo: **Diego Arce** (validación, errores y persistencia), **Eliza Curbelo** (workflow de n8n) y **Jonathan Gomez** (lectura de consultas, armado del JSON y llamada a n8n).

## Qué hace

1. Lee las consultas pendientes desde una carpeta de archivos `.txt` (una consulta por archivo).
2. Las agrupa en lotes y envía cada lote a un Webhook de **n8n**.
3. n8n agrega la base documental al prompt y hace **una sola llamada a Gemini por lote**. Gemini clasifica cada consulta, decide si la puede responder y redacta la respuesta o el motivo de la derivación.
4. Python valida cada resultado contra el contrato de 6 campos y lo guarda en un archivo de estado.
5. En la próxima ejecución solo se reenvían las consultas nuevas o las que fallaron.

Qué **no** hace: no contacta a nadie (`needs_review` es una marca, no una notificación), no usa otras fuentes además de la base documental, no tiene interfaz para usuarios finales y trabaja solo en local con datos sintéticos.

## Arquitectura

```mermaid
flowchart LR
  I["inbox/*.txt"] --> P["processor.py<br/>(Python)"]
  P -- "POST {queries:[...]}" --> W["Webhook n8n<br/>(Docker)"]
  W --> K["knowledge_base.md"]
  W --> G["Gemini<br/>1 llamada por lote"]
  G --> W
  W -- "{results:[...]}" --> P
  P --> S[("data/state.json")]
```

| Componente | Responsabilidad | No hace |
|---|---|---|
| Python | Lee el inbox, decide qué enviar, arma lotes, llama al Webhook, valida el contrato, registra errores y guarda el estado | Decidir si una consulta se responde o se deriva |
| n8n | Recibe el lote, lee la base documental, llama a Gemini con salida estructurada y devuelve los resultados | Escribir archivos o guardar estado |
| Gemini (`gemini-3.5-flash-lite`, temperatura 0) | Elige categoría, decide `resolved` o `needs_review`, redacta `answer` o `reason` y lista las fuentes | Usar datos que no estén en la base |

El detalle de las decisiones (por qué un solo JSON de estado, por qué una sola llamada al modelo, cómo se tratan las consultas con varias partes) está en [`docs/diseno.md`](docs/diseno.md).

## Estructura del repositorio

| Ruta | Qué es |
|---|---|
| `centro_horizonte/processor.py` | Punto de entrada. Orquesta lectura, lotes, envío, validación y guardado |
| `centro_horizonte/consultas.py` | Lista los `.txt`, arma `{id, question}` y forma los lotes |
| `centro_horizonte/configuracion.py` | Lee y valida `config.json` |
| `centro_horizonte/validador.py` | `ValidadorContrato`: valida un resultado (`validar`) o un lote entero (`validar_lote`) |
| `centro_horizonte/guardar_estado.py` | `GuardarEstado`: único módulo que lee y escribe el estado, con escritura atómica |
| `centro_horizonte/errores.py` | Excepciones propias: `ErrorContrato`, `ErrorEstadoCorrupto` |
| `centro_horizonte/http_client.py` | `call_n8n`: transporte HTTP hacia el Webhook (provisto por la cátedra) |
| `centro_horizonte/estado.py` | Versión anterior de la carga del estado (`cargar_o_crear_estado`, `es_pendiente`). Sin uso por ahora: ningún módulo lo importa; lo reemplaza `guardar_estado.py` |
| `tests/` | Pruebas unitarias (`test_validador.py`, `test_guardar_estado.py`, `test_arranque.py`) |
| `n8n/workflow.json` | Workflow de n8n para importar |
| `compose.yaml` | n8n 2.46.5 en Docker, con `knowledge/` montada en solo lectura |
| `config.example.json` | Configuración de ejemplo, sin secretos |
| `knowledge/knowledge_base.md` | Base documental (5 fuentes) |
| `inbox/` | Consultas de entrada (`consulta_001.txt` a `consulta_012.txt`) |
| `data/state.json` | Estado de ejecución (se crea solo; está en `.gitignore`) |
| `docs/` | Diseño, bitácoras, pruebas y los documentos de la cátedra (especificación, criterios, guía de inicio, README original del starter) |
| `plantillas/`, `recursos/` | Material de la cátedra |

## Requisitos

- Python 3.11 o posterior. No usa librerías externas (solo la biblioteca estándar).
- Docker con Compose v2 (o Docker Desktop).
- Una clave de Gemini API ([Google AI Studio](https://aistudio.google.com/apikey)). La clave se carga **solo** como credencial dentro de n8n, nunca en el código ni en `config.json`.

## Instalación

Los comandos se ejecutan desde la raíz del repositorio.

### 1. Levantar n8n

```bash
docker compose up -d --wait
docker compose ps
```

Abrir <http://localhost:5678> y crear la cuenta local de n8n. Para más detalle o problemas al iniciar, ver la [guía de inicio](docs/guia_de_inicio.md).

Comprobar que la base documental está montada:

```bash
docker compose exec n8n ls -l /files/knowledge/knowledge_base.md
```

### 2. Importar el workflow

1. En n8n: **Credentials → Add credential → Google Gemini (PaLM) API** y pegar la clave.
2. Crear un workflow nuevo y usar **Import from file** con `n8n/workflow.json`.
3. Abrir el nodo **Modelo Gemini** y seleccionar la credencial creada.
4. Guardar y **activar** el workflow (o publicarlo). La URL de producción queda en `http://127.0.0.1:5678/webhook/consultas`.

### 3. Configurar el procesador

```bash
# macOS / Linux
cp config.example.json config.json
```

```powershell
# Windows (PowerShell)
Copy-Item config.example.json config.json
```

| Clave | Qué indica | Valor de ejemplo |
|---|---|---|
| `webhook_url` | URL del Webhook de n8n | `http://127.0.0.1:5678/webhook/consultas` |
| `inbox_dir` | Carpeta de consultas | `inbox` |
| `state_file` | Archivo de estado | `data/state.json` |
| `batch_size` | Máximo de consultas por lote (opcional, por defecto 5) | `5` |

Las rutas relativas se interpretan desde la carpeta donde está `config.json`. `processor.py` busca `config.json` siempre en la raíz del repositorio (la carpeta que contiene `centro_horizonte/`, constante `RUTA_CONFIGURACION`), así que `inbox_dir` y `state_file` se resuelven desde la raíz.

## Uso

Con n8n corriendo y el workflow activo, desde la raíz del repositorio:

```bash
# macOS / Linux
python3 -m centro_horizonte.processor
```

```powershell
# Windows (PowerShell)
python -m centro_horizonte.processor
```

Se ejecuta como módulo (`-m`) porque el paquete usa importaciones relativas: `python centro_horizonte/processor.py` falla con `ImportError`.

Salida esperada en la primera ejecución con las 12 consultas públicas:

```text
Resumen: 8 resolved, 4 needs_review, 0 error.
```

Si se vuelve a ejecutar sin cambios, no se envía nada:

```text
No hay consultas pendientes.
Resumen: 8 resolved, 4 needs_review, 0 error.
```

### Agregar una consulta

Crear un archivo `.txt` nuevo en `inbox/`, con la pregunta como único contenido. El nombre sin extensión es el identificador (`consulta_013.txt` → `consulta_013`). Para repetir una prueba con una consulta ya finalizada, usar un **nombre nuevo**: el procesador no vuelve a enviar una consulta `resolved` o `needs_review`.

### Empezar de cero

Borrar `data/state.json`. En la siguiente ejecución se reenvían todas las consultas.

## Formato de entrada y salida

### Lo que Python envía a n8n (un POST por lote)

```json
{
  "queries": [
    {"id": "consulta_001", "question": "¿Necesito saber programar para inscribirme en Programación Inicial?"},
    {"id": "consulta_002", "question": "..."}
  ]
}
```

### Lo que n8n devuelve

```json
{
  "results": [
    {
      "id": "consulta_001",
      "category": "cursos",
      "status": "resolved",
      "answer": "No. ...",
      "reason": null,
      "sources": ["cursos"]
    }
  ]
}
```

Cada elemento de `results` cumple el contrato de 6 campos de la [especificación técnica](docs/especificacion_tecnica.md):

| Campo | Regla |
|---|---|
| `id` | Igual al enviado |
| `category` | `institucion`, `cursos`, `inscripciones`, `horarios`, `calendario`, `certificaciones` o `fuera_de_alcance` |
| `status` | `resolved` o `needs_review` (`fuera_de_alcance` nunca puede ser `resolved`) |
| `answer` | Texto no vacío si `resolved`; `null` si `needs_review` |
| `reason` | `null` si `resolved`; texto no vacío si `needs_review` |
| `sources` | Lista sin repetidos de `institucion`, `cursos`, `inscripciones`, `calendario`, `certificaciones`. Al menos una si `resolved` |

> **Desvío consciente de la especificación:** la especificación describe un objeto por llamada. Enviamos el lote completo en un solo JSON para no superar el límite de solicitudes de la capa gratuita de Gemini. Cada elemento sigue el contrato individual sin cambios. La justificación está en [`docs/diseno.md`](docs/diseno.md).

En consultas con varias partes donde alguna no tiene respaldo, el estado es `needs_review` y `reason` informa primero lo que sí se puede responder, luego qué se deriva y por qué.

### El archivo de estado (`data/state.json`)

Un diccionario indexado por id. Ejemplo de un resultado y de un error:

```json
{
  "consulta_001": {
    "id": "consulta_001", "category": "cursos", "status": "resolved",
    "answer": "...", "reason": null, "sources": ["cursos"],
    "attempts": 1, "updated_at": "2026-12-10T14:45:01-03:00"
  },
  "consulta_013": {
    "id": "consulta_013", "status": "error",
    "error": "El Webhook devolvió HTTP 500",
    "attempts": 2, "updated_at": "2026-12-10T14:46:10-03:00"
  }
}
```

| Estado | Quién lo asigna | Qué pasa al volver a ejecutar |
|---|---|---|
| `resolved` | Gemini, validado por Python | No se reenvía |
| `needs_review` | Gemini, validado por Python | No se reenvía |
| `error` | Python | Se reintenta una vez por ejecución (no hay ciclo de reintentos) |

## Manejo de errores

| Situación | Qué hace el procesador |
|---|---|
| `config.json` falta o es inválido | Muestra el error y termina con código 1. No envía nada |
| `state.json` corrupto | Muestra el error y termina con código 1. **No** lo sobrescribe |
| Archivo de consulta vacío o ilegible | Lo registra como `error` sin enviarlo a n8n |
| n8n no responde, timeout, HTTP distinto de 200 o JSON inválido | Todas las consultas del lote quedan en `error` con el motivo |
| La respuesta no tiene la lista `results` | Todo el lote queda en `error` y se guarda la respuesta recibida en `last_response` |
| Un resultado no cumple el contrato, falta o tiene el id repetido | Solo **esa** consulta queda en `error`; las demás del lote se guardan normalmente |

Los tiempos están ordenados: n8n corta cada ejecución a los 60 s y Python espera hasta 90 s, así el procesador siempre ve el fallo en lugar de quedarse colgado. El estado se escribe después de cada consulta en un archivo temporal que luego se renombra, para no dejarlo a medias si el programa se interrumpe.

## Pruebas

### Pruebas unitarias

No necesitan n8n ni conexión. Desde la raíz del repositorio:

```bash
# macOS / Linux
python3 -m unittest -v
```

```powershell
# Windows (PowerShell)
python -m unittest -v
```

Cubren el validador del contrato (campos, valores permitidos, reglas entre `status`, `answer`, `reason` y `sources`, lotes con ids faltantes, repetidos o ajenos) y la persistencia (estado nuevo, estado corrupto, reintentos de `error`, no reenvío de finalizadas, escritura atómica). Son 37 pruebas y todas pasan. `test_arranque.py` comprueba que el procesador arranca como módulo (`python -m centro_horizonte.processor`) en una copia temporal con `config.json` en la raíz, y que con un estado ya finalizado informa `No hay consultas pendientes.` y termina con código 0.

### Pruebas de punta a punta

Las 12 consultas públicas, los casos adicionales y la comparación antes y después de una mejora del prompt están en [`docs/pruebas.md`](docs/pruebas.md).

Resultado esperado para las consultas públicas: `consulta_001` a `consulta_008` quedan `resolved`; `consulta_009` a `consulta_012` quedan `needs_review` (faltan datos publicados, la pregunta es ambigua o tiene una parte sin respaldo).

## Uso responsable de IA

- Gemini responde solo con la base documental incluida en el prompt y debe citar las fuentes que usó.
- Ante la duda, el sistema deriva a una persona en lugar de responder.
- Python no confía en el modelo: valida cada respuesta antes de guardarla y descarta la que no cumple el contrato.
- La clave de la API vive solo en las credenciales de n8n.
- Todos los datos son sintéticos.

## Limitaciones conocidas

- La base documental se pasa completa en el prompt. Funciona porque es corta; con una base grande haría falta recuperar fragmentos.
- Un fallo técnico en la llamada afecta a todo el lote, no a una sola consulta.
- No hay reintentos dentro de la misma ejecución; las consultas en `error` se reintentan en la siguiente.
- El tamaño de lote depende del límite de la capa gratuita de Gemini y del tiempo máximo de 60 s de n8n. Un lote muy grande puede cortar por tiempo.
- No detecta si se cambió el texto de una consulta ya finalizada con el mismo nombre de archivo.
- Las respuestas del modelo no son totalmente deterministas aunque la temperatura sea 0.

## Documentación del proyecto

- [Diseño](docs/diseno.md): decisiones y alternativas descartadas.
- [Bitácora](docs/bitacora.md) y [bitácora de uso de IA](docs/bitacoraIA.md).
- [Pruebas](docs/pruebas.md).
- [Presentación y demo](presentacion/README.md).
- Documentos de la cátedra: [especificación técnica](docs/especificacion_tecnica.md), [criterios de evaluación](docs/criterios_evaluacion.md), [guía de inicio](docs/guia_de_inicio.md) y el [README original del starter](docs/README.md).
