# Visión

[← Volver al inicio](../README.md)

## Qué es Flowbyte

Flowbyte es un asistente de reservas basado en IA para negocios que trabajan con cita previa. Lo dirige una idea: **la automatización con IA solo es útil para un negocio si es fiable**. Un asistente que inventa huecos o cancela citas por error cuesta más de lo que ahorra.

## A quién se dirige

- **Negocios pequeños y medianos con agenda:** peluquerías y barberías, clínicas, centros de estética, fisioterapia, talleres y academias.
- **Integradores** que quieren ofrecer asistentes de reserva fiables a sus clientes.

## Objetivos

1. **Atención continua:** el cliente reserva en cualquier momento, en lenguaje natural.
2. **Cero acciones no confirmadas:** el cliente aprueba explícitamente cada cambio en la agenda.
3. **Coherencia garantizada:** sin reservas duplicadas ni citas fantasma, ni siquiera con peticiones simultáneas.
4. **Privacidad por diseño:** los datos personales no llegan al modelo de lenguaje.
5. **Costes previsibles:** el uso del modelo tiene límites y cupos.
6. **Plataforma reutilizable:** evolucionar de un negocio a muchos (objetivo; ver [Roadmap](roadmap.md)).

## Principios de diseño

| Principio | Cómo se aplica |
|---|---|
| La IA conversa, el sistema ejecuta | El modelo solo consulta y prepara; la ejecución es determinista |
| Reglas críticas en la base de datos | Validación de franjas, solapes y estados en procedimientos almacenados |
| Verificar antes de confirmar | Una reserva se confirma solo tras comprobar la agenda |
| Ante la duda, revisión humana | Lo incierto se marca para revisión manual en lugar de adivinar |
| Mínimos datos, mínimo tiempo | Marcadores de sesión, purga y anonimización con plazos |
| Reproducible y verificable | Workflows generados por código y probados en entornos desechables |

## Caso de demostración

Todo el desarrollo y las pruebas se han hecho con **Barbería Nova**, un negocio ficticio con tres servicios: corte de pelo, barba, y corte y barba. Es el banco de pruebas del producto, no un cliente real.
