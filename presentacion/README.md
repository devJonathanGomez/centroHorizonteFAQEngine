# Presentación y demostración

## Presentación

[presentacion_ch_faq.html](presentacion_ch_faq.html) es la presentación del proyecto. Es un único archivo HTML que funciona sin conexión.

Cubre el problema, la arquitectura (Python, n8n y Gemini), la estructura del código en Python (un módulo por tarjeta), las pruebas con sus resultados y mejoras, las decisiones del equipo y la demo.

La presentación dura 8 minutos con la demo incluida.

### Cómo abrirla

Descargá o cloná el repositorio y abrí `presentacion/presentacion_ch_faq.html` en un navegador (Chrome, Firefox, Edge o Safari). GitHub muestra el código del archivo en lugar de la presentación, así que hay que abrirlo localmente.

| Tecla | Acción |
|---|---|
| ← → (o espacio) | Diapositiva anterior o siguiente |
| N | Mostrar u ocultar las notas del orador |
| D | Cambiar entre tema claro y oscuro |
| F | Pantalla completa |
| P | Pausar o reanudar el temporizador (8 minutos) |
| R | Reiniciar el temporizador |
| T | Mostrar u ocultar el temporizador |

### Pantalla táctil y mouse

Tocar o hacer click en la franja superior de la pantalla (el 38% de arriba) avanza a la diapositiva siguiente, y la franja inferior vuelve a la anterior, en cualquier lugar a lo ancho. Así se puede presentar parado a un costado de la pantalla. El centro no cambia de diapositiva, y los botones, el temporizador y los puntos de navegación no avanzan ni retroceden. Deslizar el dedo hacia los costados también cambia de diapositiva. Hacer click o tocar el temporizador lo pausa o reanuda.

## Demostración

La demo dura alrededor de 2:15, fuera de la presentación. Muestra lo que pide la consigna: una consulta resuelta con información respaldada, una consulta derivada a revisión humana, y un fallo técnico con su recuperación.

### Chat y panel QR

Desde la raíz del proyecto, prepará n8n y `config.json` como se indica más abajo. En Linux, iniciá la API con el formulario compartido en la red local. Dejá la terminal abierta durante la demo.

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r presentacion/requirements.txt
.venv/bin/python -B -m centro_horizonte.api --lan
```

En Windows (PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r presentacion/requirements.txt
.\.venv\Scripts\python.exe -B -m centro_horizonte.api --lan
```

- [Chat (respuesta inmediata)](http://127.0.0.1:8000/) consulta el webhook directamente desde la API. Podés elegir otro webhook para este chat con `--webhook-url`.
- [Panel QR](http://127.0.0.1:8000/qr) se usa desde la computadora de la demostración. El QR abre `/preguntar` en los dispositivos de la misma red. Cada envío se guarda como un `qr-*.txt` en el `inbox_dir` configurado (`inbox/` por defecto) y aparece en el panel.
- **Procesar por lotes** ejecuta el procesador con `config.json`, incluyendo todas las consultas pendientes de `inbox_dir`. El panel muestra los resultados de las consultas QR en sus mismas filas, leyendo `state_file` (`data/state.json` por defecto). Si una consulta queda en error, el mismo botón permite reintentarla.
- [Cargar ZIP](http://127.0.0.1:8000/cargar) reemplaza la base de conocimiento, las consultas o ambas desde la computadora anfitriona. El ZIP admite `knowledge/knowledge_base.md` o `knowledge_base.md` y archivos `inbox/*.txt` en UTF-8. Si contiene al menos una consulta, reemplaza todos los `.txt` del inbox configurado y descarta los resultados anteriores de las consultas afectadas. Una carpeta `inbox/` vacía deja las consultas existentes. Si el ZIP trae solo una parte, la otra se conserva.

Conectá el móvil a la misma red local que la computadora, abrí el panel en la computadora y escaneá el QR. Si no abre, escribí en el navegador del móvil la URL exacta que la terminal muestra como **Formulario compartido**.

Si esa URL usa la IP de una VPN o de Docker, ejecutá `ip -br -4 addr` en Linux o `ipconfig` en Windows. Buscá la IPv4 de la interfaz Wi-Fi o Ethernet conectada a la red del móvil. Detené la API con Ctrl+C y repetí el comando de arranque agregando esa IP después de `--lan`. Por ejemplo, si tu dirección es `192.168.1.42`, en Linux ejecutá:

```bash
.venv/bin/python -B -m centro_horizonte.api --lan 192.168.1.42
```

Actualizá el panel y volvé a escanear. Si la URL compartida abre en la computadora pero el móvil sigue sin conectarse, comprobá que la red permita comunicación entre dispositivos y que el cortafuegos de la computadora permita conexiones TCP al puerto 8000 desde esa red.

### Preparación (antes de la defensa)

1. Hacer la demo en un **clon aparte** del repositorio, nunca sobre la copia de entrega:
   ```text
   git clone <url-del-repositorio> demo_ch
   cd demo_ch
   cp config.example.json config.json
   ```
2. Levantar n8n con el workflow publicado y la credencial de Gemini configurada (ver el [README](../README.md) principal):
   ```text
   docker compose up -d --wait
   ```
3. Procesar de antemano las 12 consultas públicas para que `data/state.json` ya tenga sus resultados:
   ```text
   python3 -m centro_horizonte.processor
   ```
   Si se corre otra vez, debe imprimir `No hay consultas pendientes.`.

### 1. Consulta resuelta y consulta derivada

1. Agregar dos consultas nuevas al `inbox/`, con identificadores nuevos:
   - `inbox/consulta_020.txt`: `¿Qué requisitos hay para recibir la constancia digital?` (la base responde: se espera `resolved`, fuente `certificaciones`).
   - `inbox/consulta_021.txt`: `¿Van a abrir cursos presenciales en enero de 2027?` (la base no tiene esa información: se espera `needs_review`).
2. Ejecutar:
   ```text
   python3 -m centro_horizonte.processor
   ```
   Las dos van en un solo lote y la ejecución tarda unos segundos.
3. Mostrar los registros de `consulta_020` y `consulta_021` en `data/state.json`. En la 020 se ven `answer` y `sources`. En la 021 se ven `answer` en `null` y el motivo de la derivación en `reason`.

### 2. Fallo técnico y recuperación

1. Agregar `inbox/consulta_022.txt` con `¿Cuál es el correo de contacto?`.
2. En `config.json`, cambiar el puerto de `webhook_url` a uno sin servicio:
   `"webhook_url": "http://127.0.0.1:5999/webhook/consultas"`
3. Ejecutar `python3 -m centro_horizonte.processor`. La `consulta_022` queda en `error` con el motivo (`Connection refused`) y `attempts: 1`. Las demás no cambian.
4. Volver a poner el puerto `5678` en `webhook_url` y ejecutar de nuevo. Solo se reintenta la 022: pasa a `resolved` con `attempts: 2` y el resto no se reenvía.

### Plan B (sin red o sin n8n)

Mostrar las evidencias registradas en [docs/pruebas.md](../docs/pruebas.md):
- comprobaciones técnicas T4 (fallo de conexión) y T5 (recuperación);
- la tabla de consultas públicas, para un ejemplo resuelto y uno derivado.
