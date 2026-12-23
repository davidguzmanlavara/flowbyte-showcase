# Roadmap

[← Volver al inicio](../README.md)

## Estado actual

| Área | Implementado | Probado | Parcial | Planificado |
|---|:-:|:-:|:-:|:-:|
| Asistente conversacional | ✅ | ✅ | | |
| Reservas, cambios y cancelaciones | ✅ | ✅ | | |
| Concurrencia y coherencia | ✅ | ✅ | | |
| Privacidad frente al modelo | ✅ | ✅ | | |
| Cupos y control de gasto | ✅ | ✅ | | |
| Reconciliación y conservación de datos | ✅ | ✅ | | |
| Punto de entrada con límites por IP | | ✅ (pruebas) | 🟡 | |
| Configuración por negocio | | | 🟡 (nombre) | |
| Panel de administración | | | | ⚪ |
| Multiempresa | | | | ⚪ |
| Otros idiomas | | | | ⚪ |
| Varios profesionales o recursos | | | | ⚪ |

## Próximas fases

<p align="center"><img src="../assets/diagrams/12-roadmap.svg" alt="Fases del roadmap" width="900"></p>
<p align="center"><sub>Fases del roadmap · <a href="../assets/diagrams/12-roadmap.mmd">fuente Mermaid</a></sub></p>

1. **Configuración por negocio:** horario, zona horaria, textos del asistente y catálogo de servicios fuera del código.
2. **Despliegue público del chat:** punto de entrada con límites por IP, revisión legal del tratamiento de datos y gestión de credenciales por entorno.
3. **Multiempresa:** identificador de inquilino en los datos, bloqueo por inquilino, resolución del inquilino en el servidor y pruebas de aislamiento cruzado.
4. **Administración:** panel y API autenticados con roles; secretos y cupos por inquilino.

Más adelante: varios profesionales y recursos por negocio, otros idiomas y nuevos canales de mensajería.
