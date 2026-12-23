# Seguridad y privacidad

[← Volver al inicio](../README.md)

## Medidas

| Medida | Descripción | Estado |
|---|---|---|
| Separación conversar / ejecutar | El modelo no tiene permisos para modificar la agenda | ✅ Implementado y probado |
| Confirmación determinista | Cada cambio requiere un «sí» explícito, sin pasar por el modelo | ✅ Implementado y probado |
| Sesión fijada por el servidor | Una conversación no puede actuar sobre la solicitud de otra | ✅ Implementado y probado |
| Reglas en la base de datos | Franjas, solapes, estados y bloqueo de concurrencia | ✅ Implementado y probado |
| Usuario con permisos mínimos | La aplicación solo puede ejecutar los procedimientos necesarios | ✅ Implementado y probado |
| Marcadores de sesión | Los datos personales no llegan al modelo | ✅ Implementado y probado |
| Ejecuciones sin contenido | La orquestación no guarda los mensajes de los clientes | ✅ Implementado y probado |
| Conservación limitada | Purga y anonimización con plazos | ✅ Implementado y probado |
| Límites de uso | Cupos del modelo y límites por conversación | ✅ Implementado y probado |
| Punto de entrada restringido | Solo se expone la ruta del chat, con límites por IP | 🟡 Probado en pruebas; despliegue pendiente |
| Secretos fuera del código | Credenciales e identificadores se inyectan desde el entorno | ✅ Implementado |
| Aislamiento entre empresas | Separación de datos por inquilino | ⚪ Planificado (hoy, una instalación por negocio) |
| Panel con autenticación y roles | Administración segura | ⚪ Planificado |

## Ciclo de vida de los datos

<p align="center"><img src="../assets/diagrams/10-ciclo-datos.svg" alt="Ciclo de vida de los datos" width="900"></p>
<p align="center"><sub>Ciclo de vida de los datos · <a href="../assets/diagrams/10-ciclo-datos.mmd">fuente Mermaid</a></sub></p>

## Entornos de prueba aislados

- Red interna **sin acceso a Internet**.
- **Credenciales ficticias** generadas para cada ejecución.
- **Agenda y modelo simulados.**
- **Comprobación de aislamiento** antes de cada ejecución: los contenedores de prueba no deben alcanzar otros servicios.
- **Destrucción completa** al terminar, con verificación de que no quedan restos.

## Limitaciones actuales

Antes de un uso comercial con clientes reales quedan pasos pendientes:

- **Revisión legal** del tratamiento de datos por parte del proveedor del modelo de lenguaje.
- **Despliegue del punto de entrada** público, con límites de uso.
- **Gestión de credenciales por entorno**, separando pruebas y uso real.
- **Aislamiento entre negocios** dentro de una misma instalación (hoy, una instalación por negocio).
