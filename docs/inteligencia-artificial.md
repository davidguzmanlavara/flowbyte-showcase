# Inteligencia artificial

[← Volver al inicio](../README.md)

## Papel del modelo

Flowbyte usa **Gemini** como modelo de lenguaje. Su función está deliberadamente acotada:

| El modelo **sí** | El modelo **no** |
|---|---|
| Entiende peticiones en lenguaje natural | Crea, modifica ni cancela reservas |
| Consulta la disponibilidad | Ve nombres, teléfonos ni códigos reales |
| Prepara una solicitud para que el cliente la confirme | Elige la sesión ni la solicitud sobre la que actúa |
| Redacta las respuestas | Interpreta la confirmación final |

Así, un error del modelo, sea una alucinación o una instrucción maliciosa del usuario, no puede ejecutar cambios en la agenda.

## Privacidad frente al modelo

<p align="center"><img src="../assets/diagrams/09-privacidad-modelo.svg" alt="Sustitución de datos personales por marcadores" width="900"></p>
<p align="center"><sub>Sustitución de datos personales por marcadores · <a href="../assets/diagrams/09-privacidad-modelo.mmd">fuente Mermaid</a></sub></p>

Datos ficticios, solo como ilustración.

- Un detector propio identifica nombres, teléfonos y códigos de reserva.
- Última evaluación del detector: **135/135 casos correctos**, sin falsos negativos ni falsos positivos.
- Los valores reales solo se recuperan en la capa de ejecución, nunca en el contexto del modelo.

## Control de uso y coste

- **Cupos** por minuto y por día, registrados en la base de datos.
- **Pausa automática** cuando el proveedor indica saturación.
- **Límites por conversación** para evitar abusos.
- Cuando se agota un cupo, el asistente responde con un mensaje controlado en lugar de fallar.

## Cómo se prueba

- **Modo simulado:** un proxy local imita al proveedor del modelo con respuestas deterministas. Las baterías automáticas no hacen llamadas reales ni generan coste.
- **Pruebas con el modelo real:** rondas limitadas en el entorno de pruebas, con topes de llamadas y de gasto. Sirvieron para validar el comportamiento del asistente y dimensionar los límites de uso.

## Limitaciones actuales

- Solo en español.
- El prompt está escrito para el negocio de demostración; su configuración por negocio está planificada.
- Antes del uso comercial hay que revisar las condiciones del proveedor del modelo sobre tratamiento de datos.
