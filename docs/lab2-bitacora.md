# Bitácora del Lab 2 · ReservaSalud

Una entrada por sesión: qué hice, qué medí, qué me bloqueó y cómo lo resolví.
Las cifras que pide la guía se copian aquí; el anexo de evidencias las referencia.

**Estudiante:** Xavier Alejandro Gallo Rodas
**Código:** E018

## Sesión 1 (Partes 0 a C)

### Parte 0. Preparación del entorno

El entorno de trabajo está basado en Ubuntu 24.04 mediante
WSL2, Visual Studio Code, Git, GitHub, Python, Docker y
Docker Compose.

Se preparó el entorno virtual de Python y se instalaron
las dependencias del proyecto.

Los servicios utilizados fueron PostgreSQL para la
persistencia y Mailpit para comprobar las notificaciones.

| Servicio | Puerto local |
|---|---:|
| API ReservaSalud | 18000 |
| PostgreSQL | 15432 |
| Mailpit web | 18025 |
| SMTP | 11025 |

### Parte A. Repositorio y herramientas

Se preparó el repositorio de ReservaSalud y se trabajó
mediante ramas, issues, commits y pull requests.

Se utilizaron GitHub Actions y SonarCloud para automatizar
las comprobaciones de calidad.

Repositorio:

https://github.com/xagallo-design/reservasalud

#### Uso de inteligencia artificial

La diferencia entre utilizar código generado por una IA
y declararlo, frente a utilizarlo sin declararlo, está
en la transparencia y en la posibilidad de comprobar
la autoría y comprensión del trabajo.

El código asistido debe revisarse, ejecutarse y
comprenderse. Su utilización debe quedar registrada
según las condiciones de la guía.

La declaración no convierte automáticamente en válido
un uso que esté prohibido por las normas del laboratorio.

### Parte B. Comprensión de ReservaSalud

ReservaSalud permite reservar y cancelar citas médicas,
consultar especialidades y recuperar el historial de
citas de los pacientes.

#### B.3. Reglas de negocio

| Regla | Resultado esperado |
|---|---|
| Especialidad reconocida | Se admite la solicitud |
| Teléfono válido | Se admite la solicitud |
| Fecha futura | Se admite la solicitud |
| Día laborable | Se admite la solicitud |
| Inicio entre las 08:00 y las 19:30 | Se admite la solicitud |
| Minutos múltiplos de 15 | Se admite la solicitud |
| Profesional disponible | Se admite la reserva |
| Sin profesionales disponibles | HTTP 409: No hay profesionales libres |
| Cita inexistente al cancelar | HTTP 404: La cita no existe |
| Cita previamente cancelada | HTTP 409: La cita ya estaba cancelada |
| Cita pasada | HTTP 409: La cita ya ha pasado |
| Cancelación con menos de 24 horas | HTTP 409: Solo se puede cancelar con 24 horas de antelación |

Las solicitudes que incumplen las condiciones de
validación deben rechazarse.

La duración de las citas depende de la especialidad:

| Especialidad | Duración |
|---|---:|
| Cardiología | 45 minutos |
| Dermatología | 30 minutos |
| Medicina general | 30 minutos |

#### B.4. Mapa de componentes

Arquitectura inicial:

    Navegador / curl
           |
           v
        main.py
           |
           v
      ServicioCitas
       /    |    \
      v     v     v
    SQL    SMTP   Reloj
 PostgreSQL Mailpit Sistema

Se identifican tres flechas rojas:

- Dependencia de PostgreSQL.
- Dependencia del servidor SMTP.
- Dependencia del reloj del sistema.

Las dos primeras obligan a disponer de infraestructura
para ejecutar determinadas pruebas del servicio original.

La tercera dificulta la reproducción determinista de
las pruebas relacionadas con fechas y horas.

### Parte C. Diagnóstico inicial

#### C.1. Línea base de SonarCloud

| Medida | Valor inicial | Interpretación |
|---|---:|---|
| Líneas de código | 431 | Tamaño del código analizado |
| Vulnerabilidades | 7 | Problemas de seguridad detectados |
| Security Hotspots | 0 | Sin hotspots de seguridad registrados |
| Duplicación | 0,0 % | Sin duplicación detectada |
| Deuda técnica | 36 minutos | Esfuerzo estimado de corrección |
| Ratio de deuda técnica | 0,3 % | Deuda respecto al coste estimado de desarrollo |
| Mantenibilidad | A | Calificación favorable de SonarCloud |

Una calificación A no implica que el sistema carezca
de problemas arquitectónicos o de seguridad.

Evidencia: E4.

#### C.2. Complejidad ciclomática

La complejidad ciclomática mide el número de caminos
linealmente independientes de una función.

Para cancelar se identifican cuatro decisiones:

1. Comprobar si existe la cita.
2. Comprobar si permanece activa.
3. Comprobar si la cita ya ha pasado.
4. Comprobar la antelación de 24 horas.

Cálculo:

    V(G) = número de decisiones + 1
    V(G) = 4 + 1
    V(G) = 5

El resultado de Ruff para reservar fue V(G) = 13.

Se propone un umbral máximo de 10 para el código nuevo,
con el objetivo de facilitar la comprensión, reducir
el número de caminos y mejorar la capacidad de prueba.

Sin controlar el reloj, las pruebas temporales dependen
del instante de ejecución. Las cinco rutas pueden
plantearse, pero los límites temporales no se pueden
reproducir con la misma precisión que con un reloj falso.

Evidencia: E5.

#### C.3. Hotspots de mantenimiento

| Archivo | Cambios | Suma de V(G) | Cambios x V(G) |
|---|---:|---:|---:|
| servicio_citas.py | 10 | 24 | 240 |
| main.py | 3 | 5 | 15 |

Cálculo:

    240 / 15 = 16

El principal hotspot es servicio_citas.py, cuyo
indicador es 16 veces superior al de main.py.

Distribución de cambios del servicio:

| Autor | Cambios | Porcentaje |
|---|---:|---:|
| Marta | 8 | 80 % |
| Óscar | 2 | 20 % |

El 80 % de los cambios se concentra en una persona.

Esto indica un posible riesgo de concentración de
conocimiento, aunque el historial de commits por sí
solo no permite determinar con certeza el bus factor.

Evidencia: E5.

#### C.4. Cálculo de la deuda técnica

Datos iniciales:

- Líneas de código: 431.
- Coste estimado por línea: 30 minutos.
- Deuda técnica: 36 minutos.
- Jornada laboral: 8 horas.

Coste estimado de desarrollo:

    431 x 30 = 12.930 minutos

Conversión a horas:

    12.930 / 60 = 215,5 horas

Conversión a jornadas:

    215,5 / 8 = 26,9375 jornadas

Conversión de la deuda:

    36 / 60 = 0,6 horas

Ratio:

    Ratio = deuda / coste estimado x 100

    Ratio = 36 / 12.930 x 100

    Ratio = 0,2784 %

Redondeado a una cifra decimal:

    Ratio = 0,3 %

La calificación de mantenibilidad es A.

Sin embargo, esta calificación no refleja completamente
la concentración de responsabilidades, el acoplamiento
a infraestructura ni la dificultad de modificar el
servicio original con seguridad.

#### C.5. Análisis del problema de seguridad

Se identificó un problema de construcción de consultas
SQL mediante interpolación de cadenas en el historial
de pacientes.

Clasificación:

- Tipo: inyección SQL.
- CWE: CWE-89.
- Componente afectado: citas-api.
- Versión inicial: 0.9.0.
- Severidad propuesta: alta.

La severidad se justifica por el posible acceso no
autorizado a información de pacientes y por la
naturaleza sensible de los datos sanitarios.

La corrección consiste en utilizar consultas
parametrizadas y añadir pruebas de regresión.

No se considera necesaria la publicación de detalles
de explotación para documentar la corrección.

### Balance de la sesión 1

El diagnóstico permitió identificar la situación
inicial y establecer prioridades de mejora.

El principal problema arquitectónico era la concentración
de responsabilidades en ServicioCitas.

Las prioridades fueron mejorar la seguridad, reducir
la complejidad y facilitar la ejecución de pruebas.

## Sesión 2 (Partes D a F)

### Parte D. Plan de aseguramiento de la calidad

Se estableció el plan de ACS en:

    docs/quality/PLAN-ACS.md

El plan incluye requisitos medibles, mecanismos de
control, responsabilidades y evidencias.

#### Requisitos de calidad

| Identificador | Criterio |
|---|---|
| RC-1 | Cero vulnerabilidades altas o críticas fuera del plazo de remediación |
| RC-2 | Cero contratos arquitectónicos incumplidos |
| RC-3 | Pruebas unitarias ejecutables sin Docker |
| RC-4 | Complejidad ciclomática máxima de 10 |
| RC-5 | Disponibilidad objetivo del 99,9 % |
| RC-6 | Ratio de deuda técnica del código nuevo igual o inferior al 5 % |

La disponibilidad se mantiene como objetivo futuro.
No se afirma que haya sido medida en este laboratorio.

### Parte E. Pruebas de caracterización

Las pruebas de caracterización permiten conservar
el comportamiento observable del sistema durante
la refactorización.

Se comprobaron las reglas de negocio, los horarios,
las cancelaciones y el historial de pacientes.

#### E.3. Particiones de equivalencia

| Clase de equivalencia | Validez | Representante |
|---|---|---|
| Antes de la apertura | No válida | 07:45 |
| Dentro del horario y múltiplo de 15 minutos | Válida | 10:00 |
| Después del último inicio | No válida | 19:45 |
| Minuto no múltiplo de 15 | No válida | 10:07 |
| Sábado o domingo | No válida | Sábado a las 10:00 |

Los representantes válidos deben corresponder a
fechas futuras y días laborables.

#### E.4. Análisis de valores límite

| Límite | Justo debajo | En el límite | Justo encima |
|---|---|---|---|
| Apertura | 07:45, inválido | 08:00, válido | 08:15, válido |
| Último inicio | 19:15, válido | 19:30, válido | 19:45, inválido |

Una cita de cardiología que comienza a las 19:30
termina a las 20:15, porque su duración es de 45 minutos.

La regla limita la hora de inicio, no necesariamente
la hora de finalización. Por tanto, el horario de
inicio es válido si se cumplen las demás condiciones.

#### Pruebas de regresión de seguridad

Se incorporaron pruebas para comprobar que la consulta
del historial utiliza correctamente los parámetros.

El objetivo es impedir que los datos proporcionados
por el paciente se interpreten como instrucciones SQL.

Evidencias relacionadas: E6, E7a y E7b.

### Parte F. Revisión estructural

#### F.1. Problemas identificados

| Problema | Ubicación | Severidad propuesta | Conventional Comment |
|---|---|---|---|
| Complejidad elevada | ServicioCitas.reservar | Alta | issue: separar validación y reserva |
| Responsabilidades mezcladas | ServicioCitas | Alta | issue: separar dominio e infraestructura |
| Dependencia directa de SQLAlchemy | ServicioCitas | Alta | issue: introducir un puerto de persistencia |
| Dependencia directa de SMTP | ServicioCitas | Media | suggestion: introducir un puerto de notificación |
| Dependencia del reloj real | reservar y cancelar | Media | issue: inyectar un reloj controlable |
| Consulta SQL interpolada | historial | Alta | issue: utilizar consultas parametrizadas |
| Construcción repetida de notificaciones | reservar y cancelar | Media | suggestion: extraer la notificación |
| Consultas repetidas por profesional | historial | Media | suggestion: revisar el patrón de acceso a datos |

#### F.2. Priorización

Se priorizaron los problemas de seguridad y aquellos
que dificultaban la ejecución de pruebas.

La refactorización debía preservar el comportamiento
cubierto por las pruebas de caracterización.

#### F.3. Revisión asistida por IA

El resumen registrado durante la práctica fue:

| Clasificación | Cantidad |
|---|---:|
| Comentarios correctos | 10 |
| Comentarios discutibles | 1 |
| Alucinaciones identificadas | 0 |
| Total | 11 |

El comentario discutible estaba relacionado con
la interpretación de las credenciales por defecto.

Posteriormente, SonarCloud detectó una credencial
PostgreSQL incrustada en la configuración de producción,
que se eliminó del código.

La clasificación detallada de los comentarios debe
contrastarse con la revisión estructural y E8.

#### F.4. Comparación de revisiones

La revisión humana y la asistida coinciden en la
necesidad de reducir el acoplamiento, separar
responsabilidades y corregir los problemas de seguridad.

Una herramienta de IA puede sugerir problemas que
requieren confirmación mediante lectura del código,
pruebas y análisis estático.

No se considera suficiente aceptar automáticamente
una observación sin comprobar su fundamento.

La comparación no constituye una evaluación
independiente cuando ambas revisiones han recibido
asistencia de IA.

Evidencia: E8.

### Balance de la sesión 2

Se establecieron requisitos de calidad y pruebas que
permitieron preparar una refactorización controlada.

Las pruebas de caracterización sirvieron como
mecanismo de protección frente a regresiones.

## Sesión 3 (Partes G y H)

### Parte G. Refactorización arquitectónica

#### G.1. Arquitectura objetivo

Se reorganizó el proyecto en cuatro capas:

    src/citas_api/
        api/
        adaptadores/
        aplicacion/
        dominio/

La dirección de dependencias establecida es:

    api > adaptadores > aplicacion > dominio

El dominio contiene las reglas de negocio y las
abstracciones necesarias para los casos de uso.

Los adaptadores implementan las operaciones de
infraestructura.

#### G.2. Puertos y adaptadores

Las tres dependencias externas identificadas en
la Parte B se transformaron en puertos.

| Dependencia inicial | Puerto | Adaptador |
|---|---|---|
| PostgreSQL | RepositorioCitas | RepositorioCitasSQL |
| SMTP | Notificador | NotificadorSMTP |
| Reloj del sistema | Reloj | RelojSistema |

El reloj se trata como un puerto porque el instante
actual es una dependencia externa del comportamiento.

Un reloj falso permite controlar el tiempo de forma
determinista durante las pruebas.

#### G.3. Dominio

Se trasladaron al dominio las entidades y reglas
relacionadas con citas, profesionales, teléfonos,
horarios y cancelaciones.

El dominio no depende de FastAPI, SQLAlchemy ni SMTP.

#### G.4. Casos de uso

Se separaron los casos de uso principales:

- ReservarCita.
- CancelarCita.
- ConsultarHistorial.

Cada caso de uso depende de abstracciones y no
directamente de tecnologías de infraestructura.

#### G.5. Adaptadores

Se implementaron adaptadores para:

- Persistencia mediante SQLAlchemy y PostgreSQL.
- Notificaciones mediante SMTP.
- Obtención de la fecha y hora del sistema.

#### G.6. Composición de dependencias

La API construye las dependencias de producción
y las proporciona a los casos de uso.

Esta separación permite sustituir las implementaciones
reales por dobles durante las pruebas.

#### G.7. Comprobación de la refactorización

Se eliminó el antiguo servicio_citas.py.

Las pruebas permitieron comprobar que el comportamiento
esperado se conservaba después de la reorganización.

El verificador confirmó la existencia de las cuatro
capas y la eliminación del servicio heredado.

Evidencia: E9.

#### G.8. Pruebas unitarias y dobles

Se utilizaron dobles de prueba para sustituir:

- El repositorio de citas.
- El notificador.
- El reloj del sistema.

Resultados registrados:

| Suite | Pruebas superadas | Tiempo |
|---|---:|---:|
| Unitarias, medición E10b | 18 | 0,14 s |
| Caracterización, medición final | 31 | 3,26 s |
| Suite completa, medición final | 49 | 4,27 s |

Las mediciones corresponden a ejecuciones diferentes,
por lo que no constituyen una comparación controlada.

Cálculo orientativo del tiempo por prueba:

    tc = 3,26 / 31
    tc = 0,105161 segundos

    tu = 0,14 / 18
    tu = 0,007778 segundos

Para un ejemplo de 400 pruebas:

    N = 400
    f = 0,90

Suite completamente de caracterización:

    T1 = N x tc

    T1 = 400 x 0,105161

    T1 = 42,0644 segundos

Suite mixta:

    T2 = N x ((1 - f) x tc + f x tu)

    T2 = 400 x (0,10 x 0,105161
                + 0,90 x 0,007778)

    T2 = 7,0065 segundos

Factor de mejora estimado:

    T1 / T2 = 42,0644 / 7,0065

    T1 / T2 = 6,00 aproximadamente

Este cálculo es una estimación ilustrativa.
No sustituye una medición repetida y controlada
de ambas suites.

Las pruebas unitarias cumplen el objetivo de poder
ejecutarse sin servicios externos.

La prueba del límite de 24 horas puede ser
determinista mediante un reloj falso.

Evidencias: E10a y E10b.

### Parte H. Contratos de arquitectura

#### H.1. Configuración de import-linter

Se configuraron tres contratos:

1. Capas: api > adaptadores > aplicacion > dominio.
2. El dominio no conoce frameworks ni infraestructura.
3. Los casos de uso solo hablan con puertos.

Se habilitó el análisis de paquetes externos para
detectar dependencias hacia tecnologías prohibidas.

#### H.2. Prueba negativa

Se comprobó que introducir dependencias prohibidas
en el dominio provoca incumplimientos arquitectónicos.

El contrato de los casos de uso también puede
incumplirse aunque no se modifique aplicacion/,
porque sus dependencias transitivas pasan por
el dominio.

Ejemplo conceptual:

    aplicacion
        |
        v
      dominio
        |
        v
    infraestructura

Por tanto, no basta con revisar únicamente las
importaciones directas de cada módulo.

La herramienta debe analizar el grafo de dependencias
completo.

#### H.3. Restauración de los contratos

Después de retirar las dependencias prohibidas,
el resultado final fue:

    Capas: api > adaptadores > aplicacion > dominio KEPT

    El dominio no conoce frameworks ni infraestructura KEPT

    Los casos de uso solo hablan con puertos,
    no con tecnología KEPT

    Contracts: 3 kept, 0 broken.

Evidencias: E11a y E11b.

### Balance de la sesión 3

La arquitectura final permite separar las reglas
de negocio de las tecnologías utilizadas.

Las pruebas unitarias son más rápidas y pueden
ejecutarse sin depender de PostgreSQL o SMTP.

Los contratos arquitectónicos permiten detectar
automáticamente futuras regresiones de diseño.

## Sesión 4 (Partes I y J)

### Parte I. Automatización de la calidad

#### I.1. Gate G0

Se configuró pre-commit para comprobar:

- Espacios finales.
- Final de archivos.
- Sintaxis YAML.
- Sintaxis TOML.
- Conflictos de fusión.
- Archivos de tamaño excesivo.
- Ruff.
- Formato de código.
- Secretos incrustados.
- Contratos arquitectónicos.

La ejecución final de pre-commit superó todas
las comprobaciones.

Evidencias: E12a y E12b.

#### I.2. Gate G1

Se configuró el workflow calidad.yml mediante
GitHub Actions.

Las comprobaciones incluyen:

- Construcción y preparación del entorno.
- Análisis de estilo.
- Formato.
- Contratos arquitectónicos.
- Pruebas automatizadas.
- Análisis SAST mediante Semgrep.
- Análisis SCA mediante Trivy.

El objetivo es impedir la integración de cambios
que incumplan los criterios establecidos.

#### I.3. Gate G2

Se integró SonarCloud para analizar:

- Cobertura.
- Vulnerabilidades.
- Duplicación.
- Mantenibilidad.
- Deuda técnica.
- Security Hotspots.

Durante las comprobaciones apareció un fallo
del Quality Gate relacionado con seguridad.

SonarCloud detectó una contraseña PostgreSQL
incrustada en app.py.

La corrección consistió en exigir la variable
de entorno DATABASE_URL, evitando mantener
una contraseña por defecto en el código
de producción.

El análisis final registró cero vulnerabilidades.

#### I.4. Seguridad de las dependencias

Se revisó la dependencia python-multipart.

Se comprobó que no era necesaria para las
funcionalidades actuales del proyecto.

La dependencia se eliminó para reducir la
superficie de ataque y evitar mantener
componentes innecesarios.

##### Comparación entre Trivy y Dependabot

Trivy analiza las dependencias durante la
ejecución del pipeline y permite bloquear
la integración cuando se incumple la
política de seguridad.

Dependabot realiza un seguimiento continuado
de las dependencias y puede generar alertas
cuando se publican nuevas vulnerabilidades,
aunque no se hayan realizado nuevos commits.

Ambas herramientas son complementarias.

Trivy proporciona control durante la integración.
Dependabot facilita la vigilancia y actualización
posterior de dependencias.

#### I.5. Gate G3

Se configuró la protección de la rama main
para exigir comprobaciones y revisión antes
de integrar cambios.

Se utilizaron pull requests y CODEOWNERS
como mecanismos de control de revisión.

Durante la configuración apareció un problema
con el nombre de una comprobación obligatoria.

Se corrigió el nombre de la comprobación
para que coincidiera con el job real de
GitHub Actions.

#### I.6. Pruebas de fuego

| Evidencia | Gate | Comprobación |
|---|---|---|
| E12a | G0 | Detección de secretos |
| E12b | G0 | Contratos arquitectónicos |
| E13a | G1 | Bloqueo de seguridad mediante Trivy |
| E13b | G1/G2 | Ejecución correcta del pipeline |
| E14a | G1 | Bloqueo mediante Semgrep |
| E14b | G3 | Rechazo de fusión sin aprobación |
| E14c | G3 | Estado del PR pendiente de revisión |

Referencias:

- Trivy: https://github.com/xagallo-design/reservasalud/actions/runs/48367076379
- Semgrep: https://github.com/xagallo-design/reservasalud/actions/runs/48363478249
- Revisión obligatoria: https://github.com/xagallo-design/reservasalud/pull/35

En la prueba de revisión obligatoria se obtuvo:

    mergeStateStatus: BLOCKED
    reviewDecision: REVIEW_REQUIRED

GitHub rechazó la fusión del PR sin aprobación.

Las pruebas negativas se realizaron en ramas
separadas para no incorporar los cambios
temporales al producto final.

### Parte J. Cierre del laboratorio

#### J.1. Actualización del plan de ACS

Se actualizaron las secciones de Quality Gates
y métricas finales del plan de ACS.

| Gate | Estado |
|---|---|
| G0 | Implantado |
| G1 | Implantado |
| G2 | Implantado |
| G3 | Implantado |
| G4 | Planificado para Lab 4 |
| G5 | Planificado para Lab 3 |
| G6 | Planificado para Lab 5 |

#### Comparación de métricas

| Métrica | Inicial | Final |
|---|---:|---:|
| Complejidad ciclomática máxima | 13 | 8 |
| Líneas de código | 431 | 405 |
| Vulnerabilidades | 7 | 0 |
| Security Hotspots | 0 | 0 |
| Duplicación | 0,0 % | 0,0 % |
| Deuda técnica | 36 min | 0 min |
| Ratio de deuda técnica | 0,3 % | 0,0 % |
| Mantenibilidad | A | A |
| Cobertura global | No medida | 94,7 % |
| Pruebas de caracterización | No medida | 31 |
| Pruebas restantes | No medida | 18 |
| Pruebas totales | No medida | 49 |

#### Reducción de complejidad

    (13 - 8) / 13 x 100 = 38,46 %

La complejidad máxima final corresponde a
validar_solicitud, con V(G) = 8.

Se cumple el umbral máximo de 10.

#### Reducción de líneas de código

    (431 - 405) / 431 x 100 = 6,03 %

#### Reducción de vulnerabilidades

    (7 - 0) / 7 x 100 = 100 %

#### Reducción de deuda técnica

    (36 - 0) / 36 x 100 = 100 %

#### Cálculo final de deuda técnica

    Líneas de código = 405

    Coste por línea = 30 minutos

    Coste de desarrollo = 405 x 30

    Coste de desarrollo = 12.150 minutos

    Coste en horas = 12.150 / 60

    Coste en horas = 202,5 horas

    Coste en jornadas = 202,5 / 8

    Coste en jornadas = 25,3125

    Ratio = 0 / 12.150 x 100

    Ratio = 0,0 %

La calificación de mantenibilidad permanece en A.

La deuda registrada por SonarCloud es cero.
Esto no significa que se hayan eliminado todos
los posibles problemas futuros de mantenimiento.

#### Resultados finales de las pruebas

    pytest -q

    49 passed in 4.27s

    pytest -m caracterizacion -q

    31 passed, 18 deselected in 3.26s

El selector pytest -m unit no seleccionó pruebas
porque no se utilizaba ese marcador.

Para seleccionar las pruebas restantes se utiliza:

    pytest -m "not caracterizacion" -q

#### Comprobaciones finales

| Herramienta | Resultado observado |
|---|---|
| Pytest | 49 pruebas superadas |
| Import-linter | 3 kept, 0 broken |
| Pip check | No broken requirements found |
| Pre-commit | Todas las comprobaciones superadas |
| SonarCloud | 0 vulnerabilidades |
| Cobertura | 94,7 % |
| Complejidad máxima | 8 |

El verificador previo a la publicación de la
release mostró:

    Resultado: 31 OK · 1 FALTA

La única evidencia pendiente en ese momento
era E15, correspondiente a la publicación
de la release.

#### J.2. Release y evidencias

Versión del producto:

    1.0.0

Repositorio:

https://github.com/xagallo-design/reservasalud

Referencia de la release:

https://github.com/xagallo-design/reservasalud/releases/tag/v1.0.0

Archivos del paquete:

    evidencias-lab2-E018.tar.gz
    evidencias-lab2-E018.tar.gz.sha256

El respaldo final contiene 23 archivos de
evidencias identificados, incluida E15.

El índice se encuentra en:

    docs/evidencias/lab2/INDICE.md

La comprobación de integridad del paquete
se realiza mediante:

    sha256sum -c evidencias-lab2-E018.tar.gz.sha256

### Incidencias y resolución

| Incidencia | Resolución |
|---|---|
| Complejidad elevada del servicio original | Separación de responsabilidades |
| Dependencia de infraestructura en las pruebas | Puertos, adaptadores y dobles |
| Consultas SQL interpoladas | Consultas parametrizadas |
| Dependencia innecesaria | Eliminación de python-multipart |
| Comprobación obligatoria mal configurada | Corrección del nombre del check |
| Credencial PostgreSQL incrustada | Configuración mediante DATABASE_URL |
| Selector de pruebas unitarias incorrecto | Selección mediante not caracterizacion |

### Conclusión del laboratorio

La evolución del proyecto permitió reducir
la complejidad, eliminar las vulnerabilidades
registradas y mejorar la capacidad de prueba.

La arquitectura basada en puertos y adaptadores
facilita el mantenimiento y la sustitución
de componentes de infraestructura.

Los contratos arquitectónicos y los Quality Gates
permiten detectar automáticamente incumplimientos
antes de integrar cambios.

Los resultados muestran una reducción del 38,46 %
en la complejidad máxima, cero vulnerabilidades
registradas, cero minutos de deuda técnica y una
cobertura global del 94,7 %.

El proyecto dispone de 49 pruebas superadas y
tres contratos arquitectónicos cumplidos.

Los mecanismos implantados establecen una base
para continuar con las actividades de calidad
de los siguientes laboratorios.

### Comprobaciones definitivas del repositorio

```text
$ bash scripts/verificar_lab2.sh
== Documentación (Partes C y D)
  OK     Plan de ACS en versión 0.1
  OK     Requisitos de calidad medibles (RC-n)
  OK     ADR escritas: 3
== Pruebas (Partes E y G)
  OK     Pruebas de caracterización: 19 funciones
  OK     Pruebas parametrizadas (EP/BVA)
  OK     tests/unit/dobles.py
== Arquitectura (Partes G y H)
  OK     src/citas_api/dominio/__init__.py
  OK     src/citas_api/aplicacion/__init__.py
  OK     src/citas_api/adaptadores/__init__.py
  OK     src/citas_api/api/__init__.py
  OK     servicio_citas.py eliminado
  OK     import-linter ve los paquetes externos
  FALTA  lint-imports en verde  →  Parte H
== Gates (Parte I)
  OK     .pre-commit-config.yaml
  OK     .semgrep
  OK     .github/workflows/calidad.yml
  OK     .github/CODEOWNERS
  OK     .github/pull_request_template.md
  OK     .github/dependabot.yml
  OK     sonar-project.properties
  OK     sonar-project.properties con vuestras claves
  OK     Dependencia vulnerable resuelta
== Declaración de uso de IA (sección 4.5)
  OK     docs/lab2-ia.md
  OK     Primera línea obligatoria de la declaración
  OK     Declaración coherente (0 entradas)
  OK     Sin archivos de agente
  OK     Ningún commit con una IA como coautora
  OK     Sin marcas de texto generado en docs/
== Evidencias como código (sección 4.6)
  OK     estudiante.env con vuestro código (LAB=2)
  OK     docs/evidencias/lab2/INDICE.md
  OK     Todas las evidencias guardadas (15)
  OK     Todas las evidencias llevan vuestro código

Resultado: 31 OK · 1 FALTA
Código de salida: 1

$ gh release view v1.0.0
title:	citas-api 1.0.0
tag:	v1.0.0
draft:	false
prerelease:	false
immutable:	false
author:	xagallo-design
created:	2026-12-09T18:29:31Z
published:	2026-12-09T18:31:39Z
url:	https://github.com/xagallo-design/reservasalud/releases/tag/v1.0.0
asset:	evidencias-lab2-E018.tar.gz
asset:	evidencias-lab2-E018.tar.gz.sha256
--
## What's Changed
* chore: activar la plantilla de Pull Request by @xagallo-design in https://github.com/xagallo-design/reservasalud/pull/8
* ci: configurar Dependabot para pip y github-actions by @xagallo-design in https://github.com/xagallo-design/reservasalud/pull/10
* docs: declaración de uso de IA y evidencias E1 y E2 by @xagallo-design in https://github.com/xagallo-design/reservasalud/pull/12
* docs: funcionamiento inicial de ReservaSalud y evidencia E3 by @xagallo-design in https://github.com/xagallo-design/reservasalud/pull/13
* build(deps): bump python-multipart from 0.0.17 to 0.0.31 in the parches-de-seguridad group across 1 directory by @dependabot[bot] in https://github.com/xagallo-design/reservasalud/pull/11
* docs(calidad): diagnóstico inicial de citas-api by @xagallo-design in https://github.com/xagallo-design/reservasalud/pull/15
* docs(calidad): plan de ACS v0.1 y ADR-0001 by @xagallo-design in https://github.com/xagallo-design/reservasalud/pull/17
* test: caracterización de citas-api by @xagallo-design in https://github.com/xagallo-design/reservasalud/pull/20
* docs: revisión estructural y auditoría de IA by @xagallo-design in https://github.com/xagallo-design/reservasalud/pull/24
* refactor: citas-api con puertos y adaptadores by @xagallo-design in https://github.com/xagallo-design/reservasalud/pull/26
* test: pruebas unitarias con dobles y medicion de suites by @xagallo-design in https://github.com/xagallo-design/reservasalud/pull/28
* build: contratos de arquitectura con import-linter by @xagallo-design in https://github.com/xagallo-design/reservasalud/pull/29
* ci: gates G0, G1 y G2 del plan de ACS by @xagallo-design in https://github.com/xagallo-design/reservasalud/pull/31
* docs: corregir evidencia E13a by @xagallo-design in https://github.com/xagallo-design/reservasalud/pull/36
* fix(seguridad): eliminar credenciales PostgreSQL incrustadas by @xagallo-design in https://github.com/xagallo-design/reservasalud/pull/38
* docs: consolidar evidencias de los gates de calidad by @xagallo-design in https://github.com/xagallo-design/reservasalud/pull/39
* docs: cerrar plan de ACS y preparar version 1.0.0 by @xagallo-design in https://github.com/xagallo-design/reservasalud/pull/41

## New Contributors
* @dependabot[bot] made their first contribution in https://github.com/xagallo-design/reservasalud/pull/11

**Full Changelog**: https://github.com/xagallo-design/reservasalud/commits/v1.0.0
Código de salida: 0

$ sha256sum -c evidencias-lab2-E018.tar.gz.sha256
evidencias-lab2-E018.tar.gz: OK
Código de salida: 0

$ gh repo view --json nameWithOwner,visibility,url
{"nameWithOwner":"xagallo-design/reservasalud","url":"https://github.com/xagallo-design/reservasalud","visibility":"PUBLIC"}
Código de salida: 0

Evidencias presentes: 23/23
```
