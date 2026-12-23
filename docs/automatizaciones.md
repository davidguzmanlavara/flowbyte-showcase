# Automatizaciones

[← Volver al inicio](../README.md)

Flowbyte se orquesta con **n8n**. Los procesos no se dibujan a mano: un **generador escrito en Python** los produce a partir de una definición en código. Así se pueden revisar como código, reproducir sin variaciones y comprobar automáticamente antes de desplegarlos.

## Procesos

| Proceso | Qué hace | Se activa |
|---|---|---|
| Asistente IA | Conversa con el cliente, aplica privacidad y cupos y usa las herramientas | Cada mensaje del chat |
| Consultar disponibilidad | Calcula los huecos libres | Herramienta del modelo |
| Preparar solicitud | Registra una solicitud pendiente de confirmar | Herramienta del modelo |
| Gestionar confirmación | Interpreta el «sí» o «no» y lanza la operación | Respuesta del cliente |
| Crear / Modificar / Cancelar | Ejecutan la operación en la base de datos y en la agenda | Confirmación |
| Reconciliador | Detecta estados atascados y eventos huérfanos; purga y anonimiza datos | Periódico |
| Gestor de errores | Registra los fallos de cualquier proceso | Error en cualquier proceso |

<p align="center"><img src="../assets/diagrams/08-procesos.svg" alt="Procesos automatizados" width="900"></p>
<p align="center"><sub>Procesos automatizados · <a href="../assets/diagrams/08-procesos.mmd">fuente Mermaid</a></sub></p>

<p align="center"><img src="../assets/screenshots/01-n8n-procesos-desplegados.png" alt="Lista de procesos desplegados en n8n" width="820"></p>
<p align="center"><sub><b>Captura real</b> de una instancia de pruebas desechable con credenciales ficticias: los procesos generados por código, ya desplegados en n8n.</sub></p>

<p align="center"><img src="../assets/screenshots/02-n8n-confirmacion-determinista.png" alt="Proceso de confirmación determinista en n8n" width="900"></p>
<p align="center"><sub><b>Captura real</b> del proceso «Gestionar confirmación»: decide entre confirmar o rechazar y lanza la operación correspondiente, sin modelo de lenguaje. Se han ocultado las referencias internas a otros procesos.</sub></p>

## Garantías del generador

Antes de cada despliegue, una auditoría automática comprueba los procesos generados:

- Todas las salidas de error están conectadas.
- Las referencias entre procesos apuntan a procesos existentes.
- Los procesos de producción no guardan el contenido de las ejecuciones.
- No hay claves ni secretos en claro.
- Las herramientas del modelo son exactamente las previstas.

Última ejecución: **21/21 comprobaciones superadas**.

## Reconciliación

El reconciliador corrige automáticamente los fallos parciales:

- **Bloqueos atascados:** operaciones que empezaron y no terminaron.
- **Eventos huérfanos:** eventos en la agenda sin reserva correspondiente.
- **Conservación de datos:** purga y anonimización con plazos definidos.

Por defecto funciona en **modo informe**: señala lo que encuentra sin cambiarlo. El modo activo se habilita por configuración.

## Despliegue reproducible

Las piezas configurables de cada instalación (credenciales, punto de entrada y nombre del negocio) se inyectan desde el entorno. No están fijadas en el código. Una misma definición genera los procesos para pruebas o para una instalación real.
