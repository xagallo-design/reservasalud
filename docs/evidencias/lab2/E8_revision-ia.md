Herramienta: ChatGPT | Fecha: 2026-12-06 | Medio: chat

# Revisión de código asistida por IA

## Prompt

Actúa como revisor senior de código Python. Revisa este
archivo como si fuera un Pull Request. Para cada problema
indica: línea, principio o regla que incumple, gravedad
(alta, media, baja) y una propuesta concreta de cambio.
Incluye diseño (SOLID), seguridad, pruebas y estilo.

## Alcance

Archivo original: src/citas_api/servicio_citas.py.
Versión de referencia: 0.9.0.

Las líneas pueden variar tras las modificaciones de la Parte E.

## Hallazgos

| ID | Líneas originales | Principio o regla | Gravedad | Hallazgo y propuesta |
|---|---|---|---|---|
| IA-01 | 29-201 | SRP | Alta | ServicioCitas concentra demasiadas responsabilidades. Separar dominio, aplicación e infraestructura. |
| IA-02 | 30-38, 131-133, 172-174 | DIP | Alta | Dependencia directa de SQLAlchemy y SMTP. Introducir puertos e inyección de dependencias. |
| IA-03 | 15, 88-91 | DRY y OCP | Media | Duplicación de las duraciones. Centralizar las reglas en DURACIONES. |
| IA-04 | 176-184 | CWE-89 | Alta | Consulta SQL original construida mediante interpolación. Utilizar parámetros y pruebas de regresión. |
| IA-05 | 121-133, 163-174 | DRY | Media | Duplicación del envío SMTP. Extraer un adaptador de notificaciones. |
| IA-06 | 80, 153, 155 | Testabilidad | Alta | Dependencia del reloj real. Introducir un puerto Reloj y un reloj fijo para pruebas. |
| IA-07 | 179-200 | Rendimiento | Media | Consultas N+1 en el historial. Utilizar JOIN en el adaptador SQL. |
| IA-08 | 31-34 | Configuración segura | Media | Credenciales predeterminadas. Evaluar configuración externa según el entorno. |
| IA-09 | 99-109 | Integridad funcional | Alta | Disponibilidad basada en igualdad de inicio. Registrar el defecto y preservar el comportamiento durante la refactorización. |
| IA-10 | 93-133, 144-174 | Fiabilidad | Media | Persistencia y notificación no atómicas. Evaluar reintentos o Transactional Outbox. |
| IA-11 | 76-79 | Ruff B904 | Baja | Encadenamiento de excepciones no explícito. Utilizar raise from exc o raise from None. |

## Resumen

- Hallazgos de gravedad alta: 5.
- Hallazgos de gravedad media: 5.
- Hallazgos de gravedad baja: 1.
- Total: 11 hallazgos.

## Recomendaciones

Priorizar la seguridad, la separación de responsabilidades
y la independencia respecto a la infraestructura.

Mantener las pruebas de caracterización durante toda
la refactorización.

Introducir un repositorio en memoria, un notificador
espía y un reloj fijo para las pruebas unitarias.

## Limitaciones

Revisión asistida por IA basada en el código original.
No se han ejecutado pruebas desde ChatGPT.
La rama actual debe contrastarse con las evidencias reales.
