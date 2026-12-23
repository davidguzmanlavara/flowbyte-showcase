# Tecnologías

[← Volver al inicio](../README.md)

| Tecnología | Uso en Flowbyte | Por qué |
|---|---|---|
| **n8n** | Orquestación de la conversación y de las operaciones | Integraciones listas para usar y ejecución visual y auditable |
| **Python** | Generador de procesos, pruebas y auditorías | Procesos reproducibles y revisables como código |
| **MariaDB 12** | Datos, reglas de negocio y auditoría | Procedimientos almacenados y transacciones: las reglas críticas no dependen de la orquestación |
| **Gemini** | Modelo de lenguaje | Uso de herramientas y buen rendimiento en español |
| **Google Calendar API** | Agenda del negocio | Herramienta que muchos negocios ya usan |
| **Docker** | Entornos de prueba aislados y desechables | Pruebas destructivas sin riesgo para otros entornos |
| **nginx** | Punto de entrada con límites por IP | Exposición mínima y protección frente a abusos |
| **Node.js** | Dobles de prueba (agenda y modelo simulados) y utilidades | Simulaciones ligeras y deterministas |
| **Bash / PowerShell** | Automatización de entornos y operaciones | Scripts con salvaguardas explícitas |

## Prácticas de ingeniería

- **Procesos como código**, generados y auditados automáticamente.
- **Migraciones versionadas** con marcha atrás probada.
- **Dobles de prueba** de los servicios externos para pruebas deterministas y sin coste.
- **Configuración por entorno:** sin secretos ni identificadores en el código.
- **Informes de prueba** en formato estructurado, conservados como evidencia.
