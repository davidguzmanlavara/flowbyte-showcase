# Funcionamiento

[← Volver al inicio](../README.md)

## Una conversación, paso a paso

<p align="center"><img src="../assets/diagrams/06-conversacion.svg" alt="Secuencia de una conversación con reserva" width="900"></p>
<p align="center"><sub>Secuencia de una conversación con reserva · <a href="../assets/diagrams/06-conversacion.mmd">fuente Mermaid</a></sub></p>

Datos ficticios, solo como ilustración.

## Puntos clave

1. **El modelo no ve datos personales.** Nombres, teléfonos y códigos de reserva se sustituyen por marcadores antes de cada llamada. Los valores reales se guardan en la base de datos, ligados a la sesión.
2. **El modelo solo tiene dos herramientas:** consultar disponibilidad y preparar una solicitud.
3. **La sesión la fija el sistema, no el modelo.** El modelo no puede actuar sobre la solicitud de otra conversación.
4. **La confirmación es determinista.** Un «sí» o un «no» sobre una solicitud pendiente se interpreta sin el modelo.
5. **Verificar antes de confirmar.** La reserva se confirma solo cuando el evento existe en la agenda.

## Ciclo de vida de una reserva

<p align="center"><img src="../assets/diagrams/07-ciclo-reserva.svg" alt="Estados de una reserva" width="900"></p>
<p align="center"><sub>Estados de una reserva · <a href="../assets/diagrams/07-ciclo-reserva.mmd">fuente Mermaid</a></sub></p>

## Modificaciones y cancelaciones

- El cliente se identifica con el **código de reserva** que recibe al confirmar.
- Una modificación se trata como una operación atómica: se libera la franja antigua y se reserva la nueva, o no cambia nada.
- Cada cambio pasa por el mismo protocolo: preparar, confirmar y ejecutar.

## Concurrencia

Si dos clientes piden el mismo hueco a la vez, un **bloqueo de exclusión mutua** en la base de datos garantiza que solo uno lo obtiene. El otro recibe alternativas. Las pruebas lo verifican con peticiones simultáneas.

## Cuando algo falla

| Situación | Comportamiento |
|---|---|
| La agenda no responde | La operación no se confirma; queda pendiente de reconciliación |
| El resultado es incierto | La reserva pasa a **revisión manual**; el sistema no adivina |
| El modelo supera su cupo | El asistente responde con un mensaje controlado, sin llamar al modelo |
| Un proceso falla | El gestor de errores lo registra |
| Una operación queda atascada | El reconciliador la detecta y la corrige o la señala |
