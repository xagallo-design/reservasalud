# Revisión estructural de ServicioCitas

## 1. Identificación

- Estudiante: E018
- Componente: citas-api
- Proyecto: ReservaSalud
- Fecha: 2026-12-06
- Archivo: src/citas_api/servicio_citas.py
- Versión de referencia: 0.9.0
- Modalidad: práctica con asistencia de IA

## 2. Contexto

El diagnóstico inicial muestra que ServicioCitas concentra
la mayor parte de la complejidad y de los cambios históricos
del componente.

Los resultados obtenidos son:

- Complejidad ciclomática de reservar: 13.
- Complejidad ciclomática de cancelar: 5.
- Complejidad acumulada del archivo: 24.
- Número de cambios históricos: 10.
- Hotspot: 240.
- Concentración de cambios del autor principal: 80 %.
- Deuda técnica inicial: 36 minutos.
- Ratio de deuda técnica: 0,3 %.
- Vulnerabilidades iniciales detectadas por SonarQube: 7.

Aunque la calificación de mantenibilidad es A, existen
problemas estructurales que dificultan la evolución,
la seguridad y las pruebas independientes.

Las referencias de líneas corresponden al archivo original
del laboratorio. Pueden variar tras el formateo y la
corrección de seguridad de la Parte E.

## 3. Revisión SOLID y code smells

| Principio o smell | Ubicación original | Severidad | Conventional Comment |
|---|---|---|---|
| SRP | Clase ServicioCitas, líneas 29-201 | Alta | issue (blocking): la clase combina validación, reglas de negocio, persistencia, notificaciones y errores HTTP. Tiene demasiados motivos para cambiar. Propongo separar dominio, aplicación y adaptadores. |
| DIP | Líneas 30-38, 131-133 y 172-174 | Alta | issue (blocking): el servicio crea directamente el motor SQLAlchemy y los clientes SMTP. Esto dificulta sustituir las dependencias durante las pruebas. Propongo introducir puertos e inyección de dependencias. |
| OCP | Líneas 15 y 88-91 | Media | suggestion (non-blocking): añadir una especialidad con una duración diferente obliga a revisar el diccionario y la lógica condicional. Propongo utilizar DURACIONES como única fuente de verdad. |
| DRY | Líneas 121-133 y 163-174 | Media | suggestion (non-blocking): la creación y el envío de mensajes SMTP se repiten en reservar y cancelar. Propongo extraer un adaptador de notificaciones. |
| Long Method | Líneas 67-141 | Alta | issue (blocking): reservar concentra validaciones, selección del profesional, persistencia y envío de SMS. Su complejidad ciclomática es 13. Propongo dividir las responsabilidades en operaciones de dominio y casos de uso. |
| Acoplamiento a HTTP | Líneas 12 y 67-158 | Alta | issue (blocking): las reglas de negocio lanzan HTTPException de FastAPI. Propongo excepciones de dominio traducidas a respuestas HTTP en la capa API. |
| Magic Numbers | Líneas 84-91 y 155 | Media | suggestion (non-blocking): los intervalos de 15 minutos, los horarios y las 24 horas de cancelación aparecen directamente en las condiciones. Propongo constantes de dominio con nombres descriptivos. |
| Dependencia temporal | Líneas 80, 153 y 155 | Alta | issue (blocking): el uso directo de datetime.now dificulta comprobar los límites temporales de manera determinista. Propongo un puerto Reloj y un reloj fijo para las pruebas. |
| N+1 Queries | Líneas 185-200 | Media | suggestion (non-blocking): el historial consulta el nombre del profesional por cada cita. Propongo obtener los datos mediante una consulta JOIN en el adaptador SQL. |
| Duplicación de conocimiento | Líneas 15 y 88-91 | Media | issue (non-blocking): las duraciones están definidas en dos lugares. Una modificación parcial puede producir resultados incoherentes. Propongo centralizar la regla. |

No se identifican violaciones directas de LSP o ISP con
evidencia suficiente, porque el diseño original no presenta
una jerarquía de subtipos ni interfaces explícitas relevantes.

## 4. Revisión de seguridad

### 4.1. Inyección SQL

- Clasificación: CWE-89.
- Severidad: alta.
- Ubicación original: líneas 176-184.

La implementación original del historial construye una
consulta SQL mediante interpolación del teléfono recibido.

La corrección consiste en utilizar parámetros con nombre,
separando los valores de la estructura de la consulta.

La Parte E incorpora una prueba de regresión para comprobar
el comportamiento antes y después de la corrección.

Evidencias previstas para verificar la remediación:

- E7a: prueba de seguridad en rojo.
- E7b: prueba de seguridad en verde.
- E6: suite completa de caracterización.

El estado definitivo debe comprobarse mediante los archivos
de evidencia y el código de la rama actual.

### 4.2. Configuración de infraestructura

El constructor contiene valores predeterminados de conexión
a la base de datos.

En el laboratorio son credenciales ficticias de desarrollo.
En producción deben utilizarse secretos externos y una
configuración específica del entorno.

No se considera demostrada una exposición de credenciales
reales únicamente por la presencia de estos valores.

### 4.3. Privacidad

El historial contiene información relacionada con citas
sanitarias.

Debe verificarse que el sistema disponga de mecanismos
adecuados de autenticación y autorización.

El archivo analizado no permite demostrar por sí solo
la ausencia de controles en toda la infraestructura.

## 5. Revisión de capacidad para ser probado

La clase presenta dependencias directas de:

- PostgreSQL mediante SQLAlchemy.
- SMTP para el envío de notificaciones.
- El reloj del sistema.
- FastAPI para representar errores de negocio.

El constructor crea las tablas de la base de datos,
por lo que instanciar el servicio implica realizar
operaciones de infraestructura.

Las pruebas de caracterización permiten preservar el
comportamiento existente, pero necesitan servicios externos.

La arquitectura propuesta permitirá utilizar:

- Fake: repositorio de citas en memoria.
- Spy: notificador que registra los mensajes enviados.
- Stub: reloj fijo para controlar el tiempo.

Con estos dobles se podrán comprobar las reglas de negocio
sin iniciar PostgreSQL ni Mailpit.

## 6. Revisión funcional

### 6.1. Solapamiento de citas

La consulta de disponibilidad compara únicamente la igualdad
de las horas de inicio.

Esto no garantiza que los intervalos de dos citas no se
solapen.

El defecto debe documentarse mediante un Issue independiente.
Durante la refactorización se preservará el comportamiento
caracterizado, evitando mezclar cambios estructurales con
correcciones funcionales no previstas.

### 6.2. Consistencia de las notificaciones

Las operaciones de persistencia terminan antes del envío SMTP.

Si falla el envío, la cita puede permanecer registrada o
cancelada aunque el cliente reciba un error.

Se recomienda estudiar un mecanismo de notificación fiable,
con reintentos o un patrón Transactional Outbox.

Esta mejora queda fuera del alcance inmediato de la
refactorización del Lab 2.

## 7. Auditoría de la revisión con IA

La revisión de referencia está registrada en:

[evidencia E8](evidencias/lab2/E8_revision-ia.md).

| ID | Hallazgo de IA | Clasificación | Prueba o justificación |
|---|---|---|---|
| IA-01 | ServicioCitas incumple SRP | Correcto | Las líneas 67-141 combinan validación, selección, persistencia y notificación. |
| IA-02 | Las dependencias externas dificultan las pruebas | Correcto | Las líneas 30-38 crean el motor y ejecutan crear_tablas. Las líneas 131 y 172 crean clientes SMTP. |
| IA-03 | Existe duplicación de la regla de duración | Correcto | DURACIONES aparece en la línea 15 y las duraciones vuelven a establecerse en las líneas 88-91. |
| IA-04 | El historial original presenta inyección SQL | Correcto | La línea 182 interpola el teléfono dentro de la consulta. La remediación debe contrastarse con E7a y E7b. |
| IA-05 | El envío de SMS contiene código duplicado | Correcto | Los bloques 121-133 y 163-174 crean mensajes y conexiones SMTP similares. |
| IA-06 | El reloj del sistema dificulta las pruebas deterministas | Correcto | Las líneas 80, 153 y 155 utilizan datetime.now directamente. |
| IA-07 | El historial presenta el patrón N+1 | Correcto | Las líneas 179-184 consultan las citas y las líneas 186-190 realizan una consulta adicional por cada resultado. |
| IA-08 | Las credenciales predeterminadas deberían eliminarse inmediatamente | Discutible | Las líneas 31-34 contienen valores ficticios para el entorno local. Eliminarlos puede dificultar el arranque de laboratorio. En producción sí deben exigirse secretos externos. |
| IA-09 | La lógica de disponibilidad no comprueba intervalos completos | Correcto | Las líneas 102-105 comparan inicio = :i y no los intervalos inicio-fin. |
| IA-10 | La persistencia y el envío SMTP no son atómicos | Correcto | El bloque transaccional termina antes del envío SMTP, tanto en reservar como en cancelar. |
| IA-11 | El tratamiento de ValueError incumple B904 | Correcto en la versión original | La línea 79 lanza HTTPException dentro de except sin indicar la causa. Ruff ha detectado este problema durante la Parte E. |

### Resultado de la auditoría

- Comentarios analizados: 11.
- Correctos respecto a la versión original: 10.
- Discutibles: 1.
- Alucinaciones identificadas: 0.

La ausencia de alucinaciones identificadas no demuestra
que todas las recomendaciones de una IA sean fiables.

Las clasificaciones se basan en inspección estática
del código original. No se han inventado ejecuciones
ni resultados de pruebas.

## 8. Comparación de las revisiones

La revisión estructural y la revisión asistida coinciden
en los principales problemas de SRP, DIP, duplicación
y dependencia de infraestructura.

La revisión asistida amplía el análisis con problemas
de rendimiento, consistencia de las notificaciones y
configuración de seguridad.

También identifica la inyección SQL presente en el
archivo original. Este hallazgo debe contrastarse con
la corrección y las evidencias de la Parte E.

La recomendación de eliminar las credenciales de desarrollo
requiere considerar el contexto del laboratorio, por lo que
se clasifica como discutible.

Sin pruebas de caracterización, comprobar que las propuestas
no modifican el comportamiento existente requeriría realizar
pruebas manuales de reserva, cancelación, historial y SMS.

Como ambas revisiones han sido elaboradas con asistencia de
IA para esta práctica, no constituyen una comparación
independiente entre un revisor humano y una IA.

## 9. Priorización de mejoras

| Prioridad | Mejora | Parte del laboratorio |
|---|---|---|
| P0 | Parametrizar la consulta del historial | E |
| P1 | Separar dominio y aplicación | G |
| P1 | Introducir puertos y adaptadores | G |
| P1 | Incorporar dobles de prueba | G |
| P1 | Verificar dependencias con import-linter | H |
| P2 | Centralizar reglas y constantes | G |
| P2 | Implantar controles automáticos de seguridad | I |
| P3 | Optimizar consultas del historial | Trabajo futuro |
| P3 | Mejorar la fiabilidad de las notificaciones | Trabajo futuro |

## 10. Conclusiones

El principal problema estructural de ServicioCitas es la
concentración de responsabilidades y dependencias externas.

La complejidad de reservar, el hotspot de 240 y la
concentración del conocimiento justifican la necesidad
de reducir el acoplamiento y mejorar la capacidad de prueba.

La arquitectura de puertos y adaptadores permitirá separar
las reglas de negocio de la infraestructura.

Las pruebas de caracterización actuarán como mecanismo de
protección frente a regresiones durante la refactorización.

Los contratos de arquitectura y los gates de calidad
permitirán verificar automáticamente las restricciones
introducidas por el nuevo diseño.

## 11. Referencias

- ADR-0001: arquitectura de puertos y adaptadores.
- Plan ACS v0.1.
- Evidencia E4: diagnóstico SonarQube.
- Evidencia E5: complejidad y hotspots.
- Evidencias E6, E7a y E7b: caracterización y seguridad.
- Evidencia E8: revisión asistida por IA.
