# Pruebas y validación

[← Volver al inicio](../README.md)

## Metodología

<p align="center"><img src="../assets/diagrams/11-metodologia-pruebas.svg" alt="Metodología de pruebas en pila desechable" width="900"></p>
<p align="center"><sub>Metodología de pruebas en pila desechable · <a href="../assets/diagrams/11-metodologia-pruebas.mmd">fuente Mermaid</a></sub></p>

- Cada batería registra un **estado previo** del entorno y lo compara al terminar.
- Las pruebas con datos históricos usan **datos ficticios** generados para la prueba.
- Las baterías automáticas **no hacen llamadas reales** al modelo ni a la agenda.

## Resultados más recientes (23/12/2026)

<p align="center"><img src="../assets/diagrams/resultados-pruebas.svg" alt="Resumen visual de resultados" width="860"></p>

| Batería | Qué valida | Resultado |
|---|---|---|
| Reglas SQL | Franjas, solapes, estados, bloqueo, procedimientos | 71/71 ✅ |
| Cupos (SQL) | Registro y límites de uso del modelo | 27/27 ✅ |
| Flujos completos | Crear, modificar y cancelar de principio a fin | 67/67 ✅ |
| Seguridad | Sesiones, confirmaciones y entradas maliciosas | 21/21 ✅ |
| Privacidad | Marcadores y ausencia de datos en el modelo y en las ejecuciones | 35/35 ✅ |
| Privacidad final | Conservación, purga y anonimización | 31/31 ✅ |
| Cupos (flujos) | Comportamiento del asistente al agotar el cupo | 35/35 ✅ |
| Histórico | Convivencia con reservas de un sistema anterior | 12/12 ✅ |
| Límites por IP | Punto de entrada con límites por cliente | 11/11 ✅ |
| Recuperación | Fallos de la agenda y operaciones interrumpidas | 9/9 ✅ |
| Migraciones | Aplicación y marcha atrás del esquema | 34/34 ✅ |
| Marcadores de sesión | Sustitución y recuperación de datos | 10/10 ✅ |
| Histórico (SQL) | Reservas antiguas en la base de datos | 17/17 ✅ |
| Auditoría de procesos | Comprobaciones estáticas de los procesos generados | 21/21 ✅ |
| Configuración | Configuración por entorno y errores esperados | 21/21 ✅ |
| Detector de datos personales | Nombres, teléfonos y códigos | 135/135 ✅ |
| Detección de secretos | Patrones de claves en los registros | 10/10 ✅ |
| Proxy del modelo | Cupos y comportamiento con un proveedor simulado | 13/13 ✅ |

Todas las baterías se ejecutaron en una pila desechable aislada. Las 10 baterías de la pila se completaron sin ningún fallo.

## Qué no está validado

- **Uso con clientes reales:** el sistema no se ha probado con tráfico público.
- **Carga sostenida:** no hay pruebas de rendimiento a gran escala.
- **Agenda real:** las integraciones se validaron con una agenda simulada; falta una verificación final con el servicio real.
- **Multiempresa:** no aplica todavía (no implementado).
