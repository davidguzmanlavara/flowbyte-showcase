# Capturas

[← Volver al inicio](../../README.md)

## Capturas reales incluidas

Obtenidas el 23/12/2026 en una **pila de pruebas desechable y aislada**: red interna sin Internet, cuenta de usuario y credenciales ficticias, agenda y modelo simulados. La pila se destruyó después.

| Archivo | Contenido | Revisión |
|---|---|---|
| `01-n8n-procesos-desplegados.png` | Lista de procesos desplegados en n8n | Sin credenciales, URL ni datos personales. Recortada: no aparece la barra lateral con la cuenta ficticia |
| `02-n8n-confirmacion-determinista.png` | Lienzo del proceso «Gestionar confirmación» (copia saneada) | Solo nombres de nodos; ninguna configuración abierta. Se han ocultado las tres líneas «Workflow: …» con las referencias internas a otros procesos |

## Capturas pendientes

No se han inventado capturas ni se han usado imágenes simuladas.

| # | Captura | Por qué falta | Cómo obtenerla en una sesión autorizada |
|---|---|---|---|
| 1 | **Conversación de reserva completa** | En la pila aislada el modelo está simulado y responde con un texto fijo, así que la conversación no sería representativa. El chat público de n8n necesita además cargar recursos de Internet, bloqueados en la pila | Pila desechable con el modelo real, cuenta y clave de pruebas, cupo reducido y datos ficticios. Capturar solo la ventana del chat |
| 2 | **Proceso del asistente** | El lienzo completo es demasiado ancho para leerse en una captura | Encuadrar una zona (entrada, privacidad, modelo) con el editor ampliado, sin abrir nodos |
| 3 | **Evento en la agenda** | La agenda es simulada y no tiene interfaz | Calendario de pruebas dedicado, con eventos ficticios |
| 4 | **Resultados de pruebas** | Capturar la salida de la terminal mostraría rutas locales | Terminal con un directorio de trabajo genérico y un usuario de demostración. Capturar solo las líneas de resumen |
| 5 | **Asistente al agotar el cupo** | Depende de la captura 1 | Pila desechable con cupo reducido y modelo real |

### Antes de incluir cualquier captura, comprueba que no aparecen

- URL o identificador del webhook, ni identificadores de sesión.
- Identificadores de credenciales o de procesos que no sean de demostración.
- Correos, nombres de usuario o de equipo, rutas locales o direcciones IP.
- Configuración de nodos: consultas, prompt o parámetros.
