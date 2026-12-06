# ADR-0002: Convertir la arquitectura en contratos ejecutables con import-linter

- **Estado:** propuesta
- **Fecha:** 2026-12-06
- **Decisores:** equipo de desarrollo y responsable de aseguramiento de la calidad.

## Contexto

Durante el diagnóstico inicial de citas-api se identificó un elevado
acoplamiento entre las reglas de negocio, la persistencia, las
notificaciones y el framework web.

La clase ServicioCitas concentraba responsabilidades relacionadas con
la validación de datos, la gestión de citas, el acceso a PostgreSQL,
el envío de notificaciones mediante SMTP y la obtención de la hora
actual.

Mediante la ADR-0001 se estableció una arquitectura de puertos y
adaptadores para separar estas responsabilidades y mejorar la
mantenibilidad y la capacidad para ser probado del componente.

La nueva arquitectura se organiza en cuatro capas:

- Dominio: entidades, reglas de negocio, errores y puertos.
- Aplicación: casos de uso.
- Adaptadores: implementaciones de infraestructura.
- API: interfaz HTTP y raíz de composición.

Sin embargo, la documentación de una arquitectura no garantiza
que sus restricciones se respeten durante la evolución del sistema.

Un desarrollador podría introducir accidentalmente una dependencia
de SQLAlchemy, FastAPI o SMTP dentro del dominio, provocando una
degradación progresiva de la arquitectura.

La evidencia E10b demuestra que las 18 pruebas unitarias se ejecutan
correctamente en 0,14 segundos sin contenedores activos.

Por tanto, resulta necesario proteger automáticamente la separación
de responsabilidades conseguida durante la refactorización.

## Opciones consideradas

### 1. Revisión manual de la arquitectura

Comprobar las importaciones y las dependencias entre módulos durante
la revisión de cada Pull Request.

Ventajas:

- No requiere incorporar herramientas adicionales.
- Permite valorar el contexto de cada decisión de diseño.
- Facilita la discusión entre los miembros del equipo.

Desventajas:

- Depende de la experiencia y atención del revisor.
- Puede pasar por alto dependencias transitivas.
- Aumenta el esfuerzo de revisión.
- No garantiza resultados repetibles.

### 2. Implementar una prueba propia mediante el módulo ast de Python

Desarrollar una herramienta interna que analice el árbol sintáctico
abstracto del código Python y compruebe las importaciones prohibidas.

Ventajas:

- Permite personalizar completamente las comprobaciones.
- No requiere una herramienta especializada adicional.
- Puede integrarse dentro de la suite de pruebas.

Desventajas:

- Requiere desarrollar y mantener código adicional.
- Aumenta la complejidad del proyecto.
- Es necesario implementar el análisis de dependencias transitivas.
- Existe el riesgo de introducir errores en el propio mecanismo
  de comprobación.

### 3. Utilizar import-linter

Utilizar una herramienta especializada en comprobar restricciones
arquitectónicas mediante contratos de importación.

Ventajas:

- Permite expresar las restricciones de forma declarativa.
- Detecta dependencias directas y transitivas.
- Facilita la integración con pre-commit y GitHub Actions.
- Proporciona resultados objetivos y repetibles.
- Reduce el esfuerzo de mantenimiento frente a una solución propia.

Desventajas:

- Introduce una dependencia adicional de desarrollo.
- Requiere mantener actualizados los contratos.
- No detecta todos los posibles problemas de diseño.
- Puede permitir excepciones que debiliten las restricciones.

### 4. No hacer nada

Mantener la arquitectura documentada en la ADR-0001 sin incorporar
mecanismos automáticos de verificación.

Ventajas:

- No requiere esfuerzo adicional de implantación.
- No introduce nuevas dependencias.

Desventajas:

- No protege frente a la degradación arquitectónica.
- Los incumplimientos pueden detectarse demasiado tarde.
- Aumenta el riesgo de volver al acoplamiento inicial.
- Dificulta garantizar los requisitos del plan de ACS.

## Decisión

Elegimos la opción 3: utilizar import-linter para convertir las
restricciones de la arquitectura en contratos ejecutables.

La configuración se incorpora al archivo pyproject.toml y establece
include_external_packages = true para analizar también las
dependencias de paquetes externos.

Se definen tres contratos de arquitectura.

### Contrato 1: orden de las capas

Las dependencias deben respetar la siguiente dirección:

    API
      |
      v
    Adaptadores
      |
      v
    Aplicación
      |
      v
    Dominio

Las capas internas no pueden depender de las capas externas.

El dominio constituye la capa más interna y debe permanecer
independiente de los mecanismos de infraestructura.

### Contrato 2: independencia del dominio

El dominio no puede importar frameworks ni tecnologías externas
como:

- FastAPI.
- Starlette.
- Pydantic.
- SQLAlchemy.
- Psycopg.
- smtplib.
- httpx.

Esta restricción protege las reglas de negocio frente a cambios
en las tecnologías de infraestructura.

### Contrato 3: independencia de los casos de uso

La capa de aplicación debe comunicarse con las dependencias externas
mediante los puertos definidos en el dominio.

No debe depender directamente ni transitivamente de:

- FastAPI.
- Starlette.
- SQLAlchemy.
- Psycopg.
- smtplib.

De esta manera, los casos de uso pueden ejecutarse mediante
adaptadores reales o dobles de prueba sin modificar su lógica.

### Integración con el plan de ACS

Los contratos contribuyen al requisito RC-2, relacionado con
el cumplimiento de las restricciones arquitectónicas.

La comprobación se realiza mediante:

    lint-imports

El resultado exigido es:

    Contracts: 3 kept, 0 broken.

Está previsto incorporar esta comprobación al gate G0 mediante
pre-commit y al gate G1 mediante GitHub Actions durante la Parte I.

Cualquier incumplimiento deberá impedir la integración del cambio
hasta que se corrija o se apruebe una excepción justificada.

## Validación de la decisión

La validación se realiza mediante dos pruebas complementarias.

### E11a: prueba de fuego

Se introducen temporalmente importaciones prohibidas de SQLAlchemy
y smtplib dentro del dominio.

El objetivo es comprobar que import-linter detecta tanto las
dependencias directas del dominio como las dependencias transitivas
de la capa de aplicación.

Resultado esperado:

- Contratos cumplidos: 1.
- Contratos incumplidos: 2.
- Código de salida: distinto de 0.

Las importaciones prohibidas deben eliminarse después de realizar
la comprobación.

### E11b: restauración de la arquitectura

Después de retirar las dependencias prohibidas, se ejecuta
nuevamente import-linter.

Resultado esperado:

- Contratos cumplidos: 3.
- Contratos incumplidos: 0.
- Código de salida: 0.

La combinación de ambas pruebas permite comprobar que la arquitectura
respeta las restricciones y que el mecanismo de control es capaz
de detectar una infracción.

Los resultados reales quedan registrados en los archivos E11a y
E11b del directorio de evidencias del laboratorio.

## Consecuencias

### Positivas

- Las restricciones arquitectónicas se convierten en comprobaciones
  automáticas, objetivas y repetibles.
- Se reduce el riesgo de degradación de la arquitectura.
- Se detectan dependencias prohibidas directas y transitivas.
- Se protege la independencia del dominio.
- Se facilita el mantenimiento de las pruebas unitarias aisladas.
- Se reduce la carga de trabajo de las revisiones manuales.
- Se mejora la trazabilidad entre la arquitectura y el plan de ACS.
- Se favorece el cumplimiento del principio de inversión de
  dependencias.
- Se facilita la evolución independiente de los adaptadores.

### Negativas (lo que aceptamos pagar)

- Incorporamos una herramienta adicional al entorno de desarrollo.
- Debemos mantener los contratos cuando evolucione la arquitectura.
- Aumenta ligeramente el tiempo de ejecución de los controles
  automáticos.
- Algunas restricciones de diseño no pueden expresarse únicamente
  mediante contratos de importación.
- Sigue siendo necesaria la revisión humana de los cambios.
- Una configuración incorrecta puede proporcionar una falsa
  sensación de seguridad.

### Riesgos aceptados

El principal riesgo aceptado es que un desarrollador introduzca
excepciones mediante ignore_imports para conseguir que una
comprobación vuelva a pasar sin solucionar el problema arquitectónico.

Para reducir este riesgo se establecen las siguientes medidas:

- No introducir excepciones sin una justificación técnica.
- Documentar cada excepción arquitectónica mediante una ADR.
- Revisar los cambios de configuración en los Pull Requests.
- Mantener activado include_external_packages.
- No eliminar contratos únicamente para conseguir que el pipeline
  vuelva a estar en verde.
- Revisar periódicamente las excepciones existentes.

### Cómo sabremos si nos equivocamos (indicador y umbral)

| Indicador | Umbral aceptable | Acción ante incumplimiento |
|---|---|---|
| Contratos cumplidos | 3 de 3 | Revisar las dependencias |
| Contratos incumplidos | 0 | Bloquear la integración |
| Excepciones sin ADR | 0 | Eliminar o justificar la excepción |
| Importaciones prohibidas en dominio | 0 | Trasladar la dependencia a un adaptador |
| Importaciones prohibidas en aplicación | 0 | Utilizar los puertos del dominio |
| Pruebas unitarias sin infraestructura | 100 % superadas | Revisar el acoplamiento introducido |
| Análisis de paquetes externos | Activado | Restaurar la configuración |

La decisión deberá revisarse si los contratos dejan de representar
la arquitectura real, si aparecen incumplimientos recurrentes o si
se necesitan excepciones que contradicen los principios establecidos
en la ADR-0001.

## Referencias y evidencias

- ADR-0001: arquitectura de puertos y adaptadores.
- Plan de ACS: [PLAN-ACS.md](../quality/PLAN-ACS.md).
- Configuración de contratos: [pyproject.toml](../../pyproject.toml).
- Evidencia E9: refactorización de citas-api.
- Evidencia E10a: comparación de tiempos de las suites.
- Evidencia E10b: pruebas unitarias sin infraestructura.
- Evidencia E11a: detección de incumplimientos arquitectónicos.
- Evidencia E11b: cumplimiento de los contratos de arquitectura.
- [Índice de evidencias](../evidencias/lab2/INDICE.md).
- Tema 3: aseguramiento de la calidad del software.
- Documentación de import-linter: https://import-linter.readthedocs.io/
