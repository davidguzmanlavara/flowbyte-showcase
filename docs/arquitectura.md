# Arquitectura

[← Volver al inicio](../README.md)

## Vista general

<p align="center"><img src="../assets/diagrams/03-vista-general.svg" alt="Vista general de componentes y su estado" width="900"></p>
<p align="center"><sub>Vista general de componentes y su estado · <a href="../assets/diagrams/03-vista-general.mmd">fuente Mermaid</a></sub></p>

## Componentes

| Componente | Responsabilidad | Estado |
|---|---|---|
| Chat web | Canal de conversación con el cliente | ✅ Implementado |
| Proxy de entrada | Expone solo la ruta del chat y limita peticiones por IP | 🟡 Probado en pruebas; despliegue pendiente |
| Asistente IA | Conversación, privacidad, cupos y uso de herramientas | ✅ Implementado y probado |
| Herramientas del modelo | Consultar disponibilidad y preparar solicitudes | ✅ Implementado y probado |
| Confirmación determinista | Resuelve el «sí» o «no» del cliente sin el modelo | ✅ Implementado y probado |
| Operaciones | Crear, modificar y cancelar en base de datos y agenda | ✅ Implementado y probado |
| Reconciliador | Corrige estados atascados, detecta incoherencias y aplica la conservación de datos | ✅ Implementado y probado |
| Gestor de errores | Registra los fallos de cualquier proceso | ✅ Implementado y probado |
| Base de datos | Reglas de negocio, estado y auditoría | ✅ Implementado y probado |
| Panel de administración / API | Gestión del negocio por parte del propietario | ⚪ Planificado |

## Relación entre capas

El objetivo es que el panel y la API sean otra vía de entrada a las mismas operaciones, con las mismas reglas que usa el chat. Hoy solo existe el canal de chat.

<p align="center"><img src="../assets/diagrams/04-relacion-capas.svg" alt="Relación entre el panel y la API (planificados) y el chat, el motor de IA y las operaciones (implementados)" width="900"></p>
<p align="center"><sub>Relación entre el panel y la API (planificados) y el chat, el motor de IA y las operaciones (implementados) · <a href="../assets/diagrams/04-relacion-capas.mmd">fuente Mermaid</a></sub></p>

## Decisiones de arquitectura

- **Workflows generados por código.** Los flujos de orquestación no se editan a mano: un generador los produce de forma reproducible, con comprobaciones automáticas. Por ejemplo, todas las salidas de error deben estar conectadas.
- **La base de datos es la fuente de verdad.** Las reglas críticas viven en procedimientos almacenados. Ni la orquestación ni el modelo pueden saltárselas.
- **Migraciones versionadas con marcha atrás.** Cada cambio de esquema tiene su migración y su *rollback*, ambos probados.
- **Permisos mínimos.** La aplicación usa un usuario que solo puede ejecutar los procedimientos que necesita.

## Multiempresa

**Hoy cada instalación atiende a un solo negocio.** No hay aislamiento entre empresas dentro de una misma instalación. Varias empresas solo pueden atenderse con instalaciones separadas.

El diagnóstico y el diseño objetivo están hechos:

<p align="center"><img src="../assets/diagrams/05-multiempresa.svg" alt="Hoy: una instalación por negocio. Objetivo: plataforma multiempresa" width="900"></p>
<p align="center"><sub>Hoy: una instalación por negocio. Objetivo: plataforma multiempresa · <a href="../assets/diagrams/05-multiempresa.mmd">fuente Mermaid</a></sub></p>

| Requisito para el modelo multiempresa | Estado |
|---|---|
| Reutilizar el núcleo (protocolo de confirmación, reglas SQL, privacidad, cupos) | ✅ Ya reutilizable |
| Extraer a configuración el horario, la zona horaria, los textos y el catálogo | 🟡 Parcial: solo el nombre del negocio |
| Identificador de inquilino en todas las tablas de datos | ⚪ Planificado |
| Bloqueo de concurrencia por inquilino (hoy es global) | ⚪ Planificado |
| Resolver el inquilino en el servidor, nunca a partir del cliente o del modelo | ⚪ Planificado |
| Pruebas de aislamiento cruzado (lecturas y escrituras ajenas deben fallar) | ⚪ Planificado |
| Secretos, cupos y administración por inquilino | ⚪ Planificado |

Hasta completar y probar estos pasos, Flowbyte **no se presenta como SaaS multiempresa**.
