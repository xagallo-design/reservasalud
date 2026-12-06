# ADR-0001: Refactorización a puertos y adaptadores

- **Estado:** propuesta
- **Fecha:** 2026-12-06
- **Autor:** E018
- **Decisores:** autor, revisor y Tech Lead

## Contexto

### Resultados del diagnóstico inicial

| Indicador | Resultado |
|---|---:|
| Complejidad ciclomática de reservar | 13 |
| Complejidad ciclomática de cancelar | 5 |
| Complejidad total de ServicioCitas | 24 |
| Cambios históricos de ServicioCitas | 10 |
| Hotspot de ServicioCitas | 240 |
| Hotspot de main.py | 15 |
| Concentración de cambios de Marta Ruiz | 80 % |
| Vulnerabilidades detectadas | 7 |
| Ratio de deuda técnica | 0,3 % |

### Evidencias

- [E4: diagnóstico SonarQube](../evidencias/lab2/E4_20261203T171103Z.txt)
- [E5: complejidad, hotspots y bus factor](../evidencias/lab2/E5_20261206T210928Z.txt)
- [Plan de ACS](../quality/PLAN-ACS.md)

Interpretación personal del diagnóstico:
[PENDIENTE DE REDACTAR POR E018]

## Opciones consideradas

### Opción A: arquitectura de puertos y adaptadores

- Separación entre dominio, aplicación e infraestructura.
- Inversión de dependencias.
- Persistencia, notificaciones y reloj mediante puertos.
- Posibilidad de utilizar dobles en las pruebas.
- Mayor esfuerzo inicial de refactorización.

### Opción B: arquitectura clásica por capas

- Separación entre presentación, servicio y persistencia.
- Organización sencilla.
- Menor número de abstracciones.
- Posible dependencia directa de la infraestructura.
- Menor facilidad para realizar pruebas aisladas.

### Opción C: conservar ServicioCitas y utilizar pruebas E2E

- Menor esfuerzo inmediato.
- Conservación de la implementación actual.
- Dependencia de PostgreSQL y SMTP.
- Persistencia de los problemas de acoplamiento.
- Mayor dificultad para aislar las reglas de negocio.

### Comparación de alternativas

| Criterio | Opción A | Opción B | Opción C |
|---|---|---|---|
| Esfuerzo inicial | Alto | Medio | Bajo |
| Acoplamiento esperado | Bajo | Medio | Alto |
| Facilidad de pruebas unitarias | Alta | Media | Baja |
| Separación de responsabilidades | Alta | Media | Baja |
| Riesgo inicial de regresión | Alto | Medio | Bajo |
| Mantenibilidad esperada | Alta | Media | Baja |

## Decisión

Alternativa seleccionada: opción A, arquitectura de puertos y adaptadores.

### Estructura objetivo

    src/citas_api/
    ├── dominio/
    │   ├── agenda.py
    │   ├── errores.py
    │   ├── modelos.py
    │   └── puertos.py
    ├── aplicacion/
    │   └── citas.py
    ├── adaptadores/
    │   ├── repositorio_sql.py
    │   ├── notificador_smtp.py
    │   └── reloj_sistema.py
    ├── api/
    │   └── app.py
    └── main.py

### Reglas arquitectónicas

- El dominio no depende de frameworks ni infraestructura.
- Los casos de uso dependen de los puertos.
- Los adaptadores implementan los contratos necesarios.
- La API actúa como punto de entrada y composición.
- Las pruebas de caracterización deben preservar el comportamiento existente.

### Justificación de la decisión

[PENDIENTE DE REDACTAR POR E018]

## Consecuencias

### Positivas esperadas

- Reducción del acoplamiento.
- Separación de responsabilidades.
- Pruebas unitarias sin Docker.
- Sustitución de adaptadores.
- Verificación automática de la arquitectura.

### Negativas: costes aceptados

- Mayor número de archivos y clases.
- Nuevas abstracciones.
- Esfuerzo de refactorización.
- Curva de aprendizaje.
- Riesgo temporal de regresiones.

### Cómo sabremos si nos equivocamos

| Indicador | Umbral |
|---|---|
| Pruebas de caracterización | 100 % superadas |
| Pruebas unitarias sin Docker | 100 % superadas |
| Contratos de arquitectura | 3 cumplidos y 0 rotos |
| ServicioCitas heredado | Eliminado |
| Complejidad máxima por función | 10 |

Evidencias previstas: E9, E10a, E10b, E11a y E11b.

Valoración personal de las consecuencias y criterios de revisión:


