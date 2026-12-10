# Guía de trabajo del Centro Horizonte

Este proyecto es la entrega final de un certificado en IA. El equipo debe poder explicar el código, el workflow y las decisiones durante la defensa. Tomá como referencia la consigna de la plataforma, la [especificación técnica](docs/especificacion_tecnica.md) y los [criterios de evaluación](docs/criterios_evaluacion.md). Para preparar el entorno, seguí la [guía de inicio](docs/guia_de_inicio.md).

## Trabajo por iteraciones

- Completá un objetivo pequeño y comprobable por pedido. Si implica código, implementá solo la porción necesaria para ese objetivo. Dejá el siguiente paso para otro pedido.
- Verificá el cambio y explicá en pocas líneas qué hiciste, cómo funciona y qué comprobaste. Indicá cualquier comprobación pendiente.
- Usá datos sintéticos y mantené las credenciales y los archivos de ejecución local fuera del repositorio.
- Para crear o editar `docs/bitacora.md` y `AGENTS.md`, esperá un pedido explícito del usuario sobre ese archivo. Presentale los cambios propuestos y esperá su confirmación antes de aplicarlos.

## Bitácora de IA y commits

- Antes de cada commit, agregá una entrada al final de [`docs/bitacoraIA.md`](docs/bitacoraIA.md) con la fecha, el prompt del usuario que originó la iteración, el mensaje del commit y una explicación completa de los cambios. Incluí los archivos afectados, las decisiones relevantes y las verificaciones realizadas con sus resultados.
- Si el prompt contiene una credencial, sustituí su valor por `[credencial omitida]`. Conservá todas las líneas previas de la bitácora. Si hay que corregir una entrada, agregá la aclaración al final.
- Hacé un commit local por iteración e incluí en él los cambios del objetivo y la entrada de bitácora. Revisá el diff preparado antes del commit. Al terminar, verificá que el commit exista y comunicá su identificador.
