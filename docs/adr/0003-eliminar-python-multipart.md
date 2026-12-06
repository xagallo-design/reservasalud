# ADR-0003: Eliminar la dependencia python-multipart

- **Estado:** propuesta
- **Fecha:** 2026-12-06
- **Decisores:** equipo de desarrollo de ReservaSalud.

## Contexto

La versión inicial de citas-api incluía python-multipart 0.0.17,
una dependencia con vulnerabilidades conocidas, entre ellas
CVE-2024-53981.

Dependabot actualizó la dependencia a la versión 0.0.31 mediante
el PR #11, fusionado el 6 de diciembre de 2026.

El commit 3e9c01f registra dicha actualización.

Se ha comprobado que no existen referencias a multipart, Form
o UploadFile en el código fuente y que el campo Required-by
del paquete está vacío.

Por tanto, no se ha identificado ninguna necesidad funcional
que justifique mantener esta dependencia.

## Opciones consideradas

### Opción 1: Mantener la versión actualizada

Conservar python-multipart 0.0.31.

Permite disponer de las correcciones incorporadas por Dependabot,
pero mantiene una dependencia sin uso identificado y aumenta
el esfuerzo de mantenimiento.

### Opción 2: Eliminar la dependencia

Eliminar python-multipart de requirements.in, regenerar el
lockfile y desinstalar el paquete del entorno virtual.

Reduce la superficie de ataque y evita mantener una dependencia
innecesaria.

### Opción 3: Aceptar el riesgo

Mantener una versión vulnerable y documentar una excepción.

Esta opción se descarta porque existen alternativas que permiten
reducir el riesgo sin perder funcionalidad conocida.

## Decisión

Se selecciona la opción 2: eliminar python-multipart.

La dependencia se elimina de requirements.in y requirements.txt,
y también del entorno virtual.

La comprobación mediante pip check no ha encontrado dependencias
rotas.

La aceptación definitiva de la decisión requiere superar las
pruebas y los controles de calidad del pipeline.

## Consecuencias

### Positivas

- Reducción de la superficie de ataque.
- Eliminación de una dependencia innecesaria.
- Menor esfuerzo de mantenimiento.
- Menor exposición a vulnerabilidades futuras de este paquete.
- Mayor coherencia entre las dependencias y las necesidades
  reales de la aplicación.

### Negativas

- Será necesario revisar la decisión si se incorporan
  formularios multipart o subida de archivos.
- Es necesario regenerar el lockfile y verificar las pruebas.

## Riesgos aceptados

Podría existir algún uso indirecto no identificado durante
la revisión del código.

Este riesgo se reduce mediante la revisión de dependencias,
la ejecución de pip check y las pruebas automatizadas.

## Indicadores y umbrales

| Indicador | Umbral |
|---|---|
| Referencias a python-multipart en requirements.in | 0 |
| Referencias a python-multipart en requirements.txt | 0 |
| Dependencias rotas | 0 |
| Pruebas superadas | 100 % |
| Regresiones detectadas | 0 |
| Contratos de arquitectura incumplidos | 0 |

## Referencias

- CVE-2024-53981.
- Commit 3e9c01f.
- PR #11 de Dependabot:
  https://github.com/xagallo-design/reservasalud/pull/11
- PR de implantación de los gates:
  https://github.com/xagallo-design/reservasalud/pull/31
- Plan de ACS: ../quality/PLAN-ACS.md.
- Evidencias E13a y E13b, pendientes de completar.
