<div align="center">

<img src="assets/brand/flowbyte-banner.svg" alt="Flowbyte: reservas con IA, sin sorpresas en la agenda. La IA conversa, el cliente confirma, el sistema ejecuta. 580/580 comprobaciones superadas en 18 baterías y 3 entornos aislados." width="100%">

<br>

### Asistente de reservas con inteligencia artificial para negocios con cita previa

Flowbyte atiende a los clientes por chat, en lenguaje natural: consulta la agenda y gestiona reservas, cambios y cancelaciones.<br>
**Ningún cambio se ejecuta sin una confirmación explícita del cliente, verificada por el sistema.**

<br>

![Estado: en desarrollo](https://img.shields.io/badge/estado-en_desarrollo-D97706?style=flat-square)
![Pruebas: 580/580](https://img.shields.io/badge/pruebas-580%2F580_superadas-059669?style=flat-square)
![Licencia: todos los derechos reservados](https://img.shields.io/badge/licencia-todos_los_derechos_reservados-1E1B4B?style=flat-square)

[Problema](#el-problema) · [Cómo funciona](#cómo-funciona) · [Funcionalidades](#funcionalidades) · [Arquitectura](#arquitectura) · [Capturas](#capturas-reales) · [Seguridad](#seguridad-y-privacidad) · [Pruebas](#pruebas-y-validación) · [Roadmap](#estado-y-próximos-pasos) · [Documentación](#documentación)

</div>

<br>

> [!NOTE]
> **Estado real.** Proyecto en desarrollo, validado en entornos de prueba aislados con un negocio de demostración ficticio, *Barbería Nova*. Hoy cada instalación atiende a un solo negocio. La plataforma multiempresa es la arquitectura objetivo y **todavía no está implementada**.

<br>

## El problema

Los negocios con cita previa (barberías, clínicas, centros de estética, talleres) pierden tiempo gestionando reservas a mano por teléfono o mensajería. Un asistente de IA conectado a la agenda alivia esa carga, **pero solo si el sistema es fiable**. Conectar un modelo de lenguaje directamente a la agenda trae riesgos nuevos:

<table>
<tr>
<td width="33%" valign="top"><b>Citas inventadas</b><br><sub>El modelo puede confirmar huecos que no existen y el cliente llega sin cita.</sub></td>
<td width="33%" valign="top"><b>Reservas duplicadas</b><br><sub>Dos clientes piden el mismo hueco al mismo tiempo.</sub></td>
<td width="33%" valign="top"><b>Cambios no pedidos</b><br><sub>Un mensaje ambiguo se interpreta como una orden.</sub></td>
</tr>
<tr>
<td valign="top"><b>Datos expuestos</b><br><sub>Nombres y teléfonos llegan al proveedor del modelo.</sub></td>
<td valign="top"><b>Costes sin control</b><br><sub>El uso del modelo no tiene límites.</sub></td>
<td valign="top"><b>La respuesta de Flowbyte →</b><br><sub>Separar <b>conversar</b> de <b>ejecutar</b>. El modelo nunca cambia la agenda por sí mismo.</sub></td>
</tr>
</table>

<br>

## Cómo funciona

<p align="center"><img src="assets/brand/recorrido.svg" alt="Recorrido de una reserva: el cliente escribe; el asistente IA consulta y prepara; tras el «sí» explícito del cliente, la lógica determinista valida y actúa en la agenda; la reserva se confirma solo cuando el evento existe" width="100%"></p>
<p align="center"><sub><b>Del mensaje del cliente a la reserva verificada.</b> El asistente prepara; el cliente confirma; el sistema ejecuta y comprueba el resultado.</sub></p>

| Capa | Quién decide | Qué puede hacer |
|---|---|---|
| **1 · Conversación** | Modelo de lenguaje | Entender la petición, consultar disponibilidad y *preparar* una solicitud. No puede crear, modificar ni cancelar |
| **2 · Confirmación** | Lógica determinista | Interpretar el «sí» o el «no» del cliente **sin el modelo**. La sesión la fija el servidor, no el modelo |
| **3 · Ejecución** | Base de datos y agenda | Bloquear la franja, validar, actuar sobre la agenda y **verificar** antes de confirmar |

> [!TIP]
> **Ante la duda, revisión humana.** Si el resultado de una operación es incierto (por ejemplo, la agenda no responde), la reserva no se confirma: pasa a revisión manual. Un reconciliador detecta después los estados atascados y los corrige o los señala.

<details>
<summary><b>Ver la secuencia completa de una conversación y el ciclo de vida de una reserva</b></summary>
<br>
<p align="center"><img src="assets/diagrams/06-conversacion.svg" alt="Secuencia de una conversación con reserva, con datos ficticios" width="900"></p>
<p align="center"><sub><b>Secuencia de una conversación.</b> El modelo trabaja con marcadores en lugar de datos personales; la confirmación y la ejecución ocurren fuera del modelo. Datos ficticios.</sub></p>
<br>
<p align="center"><img src="assets/diagrams/07-ciclo-reserva.svg" alt="Estados de una reserva" width="460"></p>
<p align="center"><sub><b>Ciclo de vida de una reserva.</b> Estados por los que pasa una solicitud, incluida la revisión manual cuando el resultado es incierto.</sub></p>
</details>

Paso a paso: [Funcionamiento](docs/funcionamiento.md).

<br>

## Funcionalidades

<table>
<tr>
<th width="34%">🟢 Implementado y probado</th>
<th width="33%">🟡 Parcial</th>
<th width="33%">⚪ Planificado</th>
</tr>
<tr>
<td valign="top">

- Chat en lenguaje natural (español)
- Disponibilidad calculada con la agenda y las reglas del negocio
- Reservar, modificar y cancelar con confirmación explícita
- Protección contra reservas duplicadas y peticiones simultáneas
- Datos personales ocultos al modelo
- Límites de uso y control de gasto del modelo
- Reconciliación automática y conservación limitada de datos

</td>
<td valign="top">

- **Límites por IP:** probado en un entorno aislado; despliegue público pendiente
- **Configuración por negocio:** el nombre es configurable; horario, idioma y textos todavía no

</td>
<td valign="top">

- Panel de administración y API autenticados
- Plataforma multiempresa *(diagnóstico y diseño hechos)*
- Otros idiomas
- Varios profesionales o recursos por negocio

</td>
</tr>
</table>

<br>

## Arquitectura

<p align="center"><img src="assets/diagrams/02-arquitectura-general.svg" alt="Arquitectura general: chat web, orquestación en n8n, modelo de lenguaje, base de datos MariaDB y Google Calendar" width="900"></p>
<p align="center"><sub><b>Arquitectura general.</b> El chat llega a la orquestación en n8n, que consulta al modelo de lenguaje y ejecuta las operaciones contra MariaDB y Google Calendar.<br>Azul: implementado · ámbar: parcial · gris discontinuo: planificado · verde: servicio externo.</sub></p>

| Pieza | Enfoque |
|---|---|
| **Orquestación** | Procesos en n8n **generados desde Python**: reproducibles, revisables y auditados automáticamente antes de cada despliegue |
| **Fuente de verdad** | MariaDB con procedimientos almacenados. Franjas, solapes, estados y bloqueos no dependen de la orquestación ni del modelo |
| **Cambios seguros** | Migraciones versionadas con marcha atrás probada y un usuario de aplicación con permisos mínimos |
| **Servicios externos** | Gemini como modelo de lenguaje y Google Calendar como agenda |

<p align="center"><img src="assets/diagrams/05-multiempresa.svg" alt="Hoy: una instalación por negocio. Objetivo: plataforma multiempresa" width="640"></p>
<p align="center"><sub><b>Multiempresa: hoy y objetivo.</b> Hoy, una instalación por negocio. La plataforma multiempresa está planificada: falta el identificador de inquilino, el bloqueo por inquilino y las pruebas de aislamiento cruzado. Hasta entonces, Flowbyte no se presenta como SaaS multiempresa.</sub></p>

<details>
<summary><b>Ver más diagramas: componentes, relación entre capas y procesos</b></summary>
<br>
<p align="center"><img src="assets/diagrams/03-vista-general.svg" alt="Vista general de componentes y su estado" width="900"></p>
<p align="center"><sub><b>Componentes y su estado.</b> Punto de entrada, motor de orquestación y datos y servicios, con el estado de cada pieza.</sub></p>
<br>
<p align="center"><img src="assets/diagrams/04-relacion-capas.svg" alt="Relación entre el panel y la API (planificados) y el chat, el motor de IA y las operaciones (implementados)" width="900"></p>
<p align="center"><sub><b>Relación entre capas.</b> El panel y la API (planificados) usarán las mismas operaciones que el chat.</sub></p>
<br>
<p align="center"><img src="assets/diagrams/08-procesos.svg" alt="Procesos automatizados: conversación, ejecución y procesos de fondo" width="900"></p>
<p align="center"><sub><b>Procesos automatizados.</b> Conversación (herramientas del modelo), ejecución tras la confirmación y procesos de fondo: reconciliador periódico y gestor de errores.</sub></p>
</details>

Detalle: [Arquitectura](docs/arquitectura.md) · [Automatizaciones](docs/automatizaciones.md).

<br>

## Capturas reales

Tomadas en una instancia de pruebas **desechable y aislada**, con cuenta, credenciales y datos ficticios.

<p align="center"><img src="assets/screenshots/01-n8n-procesos-desplegados.png" alt="Lista de procesos de Flowbyte desplegados en n8n" width="820"></p>
<p align="center"><sub><b>Procesos desplegados en n8n.</b> Se generan desde código y se importan sin edición manual. La lista incluye el proceso auxiliar de pruebas, marcado como «NO PRODUCCIÓN», porque la captura procede de un entorno de pruebas.</sub></p>

<br>

<p align="center"><img src="assets/screenshots/02-n8n-confirmacion-determinista.png" alt="Proceso de confirmación determinista en el editor de n8n" width="900"></p>
<p align="center"><sub><b>Confirmación determinista.</b> Decide entre confirmar o rechazar y lanza la operación (crear, modificar o cancelar) sin intervención del modelo de lenguaje. Todas las salidas de error están conectadas. Se han ocultado las referencias internas a otros procesos.</sub></p>

**Cada proceso generado se audita antes de desplegarse:**

- Todas las salidas de error están conectadas.
- Las referencias entre procesos apuntan a procesos existentes.
- Los procesos de producción no guardan el contenido de las ejecuciones.
- No hay claves ni secretos en claro.
- Las herramientas del modelo son exactamente las previstas.

> [!NOTE]
> **Captura de una conversación real: pendiente.** En el entorno aislado el modelo de lenguaje está simulado y responde con un texto fijo, así que esa captura no representaría el funcionamiento real. Se tomará en una sesión de pruebas autorizada con el modelo real y datos ficticios. Ver [capturas pendientes](assets/screenshots/PENDIENTES.md).

<br>

## Seguridad y privacidad

<p align="center"><img src="assets/diagrams/09-privacidad-modelo.svg" alt="Sustitución de datos personales por marcadores antes de llegar al modelo" width="700"></p>
<p align="center"><sub><b>Privacidad frente al modelo.</b> Nombres, teléfonos y códigos se sustituyen por marcadores antes de cada llamada; los valores reales se guardan en la base de datos, ligados a la sesión. Ejemplo ficticio.</sub></p>

| Medida | Cómo se aplica | Estado |
|---|---|---|
| El modelo no ejecuta | Solo tiene herramientas de consulta y preparación | 🟢 Implementado y probado |
| Confirmación explícita | Cada cambio requiere un «sí» del cliente, interpretado sin el modelo | 🟢 Implementado y probado |
| Sesión fijada por el servidor | Una conversación no puede actuar sobre la solicitud de otra | 🟢 Implementado y probado |
| Datos personales protegidos | Marcadores en lugar de datos reales frente al modelo | 🟢 Implementado y probado |
| Reglas en la base de datos | La orquestación y el modelo no pueden saltárselas | 🟢 Implementado y probado |
| Permisos mínimos | La aplicación solo ejecuta los procedimientos que necesita | 🟢 Implementado y probado |
| Ejecuciones sin contenido | La orquestación no guarda los mensajes de los clientes | 🟢 Implementado y probado |
| Conservación limitada | Purga y anonimización con plazos definidos | 🟢 Implementado y probado |
| Secretos fuera del código | Credenciales e identificadores se inyectan desde el entorno | 🟢 Implementado |
| Punto de entrada restringido | Solo la ruta del chat, con límites por IP | 🟡 Probado en entorno aislado; despliegue pendiente |
| Aislamiento entre empresas | Separación de datos por inquilino | ⚪ Planificado |

**Pendiente antes de un uso comercial:** revisión legal del tratamiento de datos por el proveedor del modelo, despliegue del punto de entrada público y gestión de credenciales por entorno. Ver [Seguridad y privacidad](docs/seguridad-y-privacidad.md).

<br>

## Pruebas y validación

<p align="center"><img src="assets/diagrams/resultados-pruebas.svg" alt="Resultados de pruebas del 23/12/2026: 580 de 580 comprobaciones superadas en 18 baterías" width="820"></p>
<p align="center"><sub><b>Resultados de la ejecución completa del 23/12/2026,</b> agrupados por entorno. Cifras: comprobaciones superadas / totales.</sub></p>

| Entorno | Baterías | Comprobaciones |
|---|:-:|:-:|
| Pila Docker desechable: red interna sin Internet, agenda y modelo **simulados**, credenciales ficticias | 10 | 319/319 |
| Base de datos desechable en contenedor temporal, sin red | 3 | 61/61 |
| Pruebas locales sin red, sin contenedores ni servicios externos | 5 | 200/200 |
| **Total** | **18** | **580/580** |

Antes de empezar se comprueba el aislamiento de la pila; al terminar se destruye por completo.

> [!IMPORTANT]
> **Alcance de las pruebas.** Ninguna batería llama al modelo de lenguaje real ni a una agenda real: validan la lógica del sistema con dobles de prueba. **No sustituyen** a una validación con servicios reales ni a pruebas de carga. El sistema todavía no se ha probado con clientes ni tráfico público.

<details>
<summary><b>Ver la metodología de pruebas</b></summary>
<br>
<p align="center"><img src="assets/diagrams/11-metodologia-pruebas.svg" alt="Metodología de pruebas en pila desechable" width="900"></p>
<p align="center"><sub><b>Metodología.</b> Se crea la pila, se comprueba su aislamiento, se ejecutan las baterías y se destruye.</sub></p>
</details>

Detalle por batería: [Pruebas y validación](docs/pruebas-y-validacion.md).

<br>

## Tecnologías

| Tecnología | Uso en Flowbyte |
|---|---|
| **n8n** | Orquestación de la conversación y de las operaciones |
| **Python** | Generador de procesos, pruebas y auditorías |
| **MariaDB 12** | Datos, reglas de negocio y auditoría |
| **Gemini** | Modelo de lenguaje |
| **Google Calendar API** | Agenda del negocio |
| **Docker** | Entornos de prueba aislados y desechables |
| **nginx** | Punto de entrada con límites por IP |
| **Node.js** | Dobles de prueba (agenda y modelo simulados) y utilidades |
| **Bash / PowerShell** | Automatización de entornos y operaciones |

Por qué cada una: [Tecnologías](docs/tecnologias.md).

<br>

## Estado y próximos pasos

<p align="center"><img src="assets/diagrams/12-roadmap.svg" alt="Roadmap: núcleo implementado; fases de configuración por negocio, despliegue público, multiempresa y panel" width="900"></p>
<p align="center"><sub><b>Roadmap.</b> El núcleo está implementado y probado; las fases siguientes llevan de un negocio a una plataforma.</sub></p>

| Fase | Estado | Qué incluye |
|---|---|---|
| **Núcleo del asistente** | 🟢 Implementado y probado | Conversación, reservas, concurrencia, privacidad, cupos, reconciliación |
| **1 · Configuración por negocio** | 🟡 Parcial | Horario, zona horaria, textos del asistente y catálogo fuera del código |
| **2 · Despliegue público del chat** | ⚪ Planificado | Límites por IP, revisión legal del tratamiento de datos, credenciales por entorno |
| **3 · Multiempresa** | ⚪ Planificado | Identificador y bloqueo por inquilino, pruebas de aislamiento cruzado |
| **4 · Panel y API** | ⚪ Planificado | Administración autenticada con roles; secretos y cupos por inquilino |

Más adelante: varios profesionales y recursos por negocio, otros idiomas y nuevos canales de mensajería. Ver [Roadmap](docs/roadmap.md).

<br>

## Documentación

| Documento | Contenido |
|---|---|
| [Visión](docs/vision.md) | Objetivos, público y principios de diseño |
| [Arquitectura](docs/arquitectura.md) | Componentes, relación entre capas y multiempresa |
| [Funcionamiento](docs/funcionamiento.md) | Conversación y ciclo de vida de una reserva |
| [Automatizaciones](docs/automatizaciones.md) | Procesos, garantías del generador y reconciliación |
| [Inteligencia artificial](docs/inteligencia-artificial.md) | Papel y límites del modelo |
| [Seguridad y privacidad](docs/seguridad-y-privacidad.md) | Medidas y limitaciones |
| [Pruebas y validación](docs/pruebas-y-validacion.md) | Metodología y resultados por batería |
| [Tecnologías](docs/tecnologias.md) | Stack y motivos |
| [Roadmap](docs/roadmap.md) | Estado actual y fases |
| [Diagramas](assets/diagrams/README.md) · [Capturas](assets/screenshots/PENDIENTES.md) | Material gráfico y capturas pendientes |

<br>

> [!IMPORTANT]
> **Todos los derechos reservados.** Este repositorio presenta Flowbyte con fines informativos y de portfolio. **No es software de código abierto:** no contiene el código fuente ni concede licencia para copiar, modificar, distribuir o reutilizar el software, su diseño ni estos materiales. *Barbería Nova* es un negocio ficticio y los datos de los ejemplos son ficticios. Ver [Aviso legal](AVISO_LEGAL.md).

---

<div align="center">
<img src="assets/brand/flowbyte-logo.svg" alt="" width="28">
<br>
<sub><b>Flowbyte</b> · Asistente de reservas con IA · Proyecto en desarrollo</sub>
<br>
<sub>© 2026 Flowbyte. Todos los derechos reservados. · <a href="AVISO_LEGAL.md">Aviso legal</a></sub>
</div>
