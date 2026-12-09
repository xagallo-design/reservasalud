# Plan de ACS · ReservaSalud · v0.1

## Control de versiones

| Versión | Fecha | Autor | Cambios |
|---|---|---|---|
| 0.0 | — | — | Plantilla inicial |
| 0.1 | 2026-12-06 | E018 | Plan inicial de ACS |

## 1. Propósito, alcance y contexto

Producto: ReservaSalud.
Componente: citas-api.
Versión inicial: 0.9.0.

Alcance funcional:
- Reserva de citas.
- Cancelación de citas.
- Consulta del historial de pacientes.
- Consulta de especialidades.

### Requisitos de calidad

| ID | Característica ISO/IEC 25010 | Requisito medible | Verificación |
|---|---|---|---|
| RC-1 | Seguridad: confidencialidad | 0 vulnerabilidades altas o críticas fuera del plazo de corrección | Semgrep, Trivy y SonarQube |
| RC-2 | Mantenibilidad: modularidad | 0 contratos de arquitectura rotos en main | import-linter |
| RC-3 | Mantenibilidad: capacidad para ser probado | 100 % de pruebas unitarias superadas sin Docker | pytest |
| RC-4 | Mantenibilidad: analizabilidad | Complejidad ciclomática máxima de 10 por función | Ruff |
| RC-5 | Fiabilidad: disponibilidad | Disponibilidad mensual igual o superior al 99,9 % | Lab 5 |
| RC-6 | Mantenibilidad: analizabilidad | Ratio de deuda técnica del código nuevo igual o inferior al 5 % | SonarQube |

### GQM

| Requisito | Objetivo | Pregunta | Métrica |
|---|---|---|---|
| RC-1 | Proteger los datos | ¿Existen vulnerabilidades fuera de plazo? | Número de vulnerabilidades fuera de plazo |
| RC-2 | Mantener la arquitectura | ¿Se respetan las dependencias? | Contratos rotos |
| RC-3 | Facilitar las pruebas | ¿Funcionan sin infraestructura? | Porcentaje de pruebas superadas |
| RC-4 | Reducir la complejidad | ¿Existen funciones demasiado complejas? | V(G) máxima |
| RC-5 | Mantener la disponibilidad | ¿Está disponible el servicio? | Disponibilidad mensual |
| RC-6 | Controlar la deuda técnica | ¿Se introduce demasiada deuda? | Ratio de deuda nueva |

Justificación personal de los requisitos y umbrales:
[PENDIENTE DE REDACTAR POR E018]

## 2. Marco normativo

| Normativa | Aspecto que debe evaluarse |
|---|---|
| RGPD | Protección de datos personales y datos de salud |
| CRA | Aplicabilidad de los requisitos de ciberseguridad al producto |
| NIS2 | Aplicabilidad según la entidad y actividad |
| AI Act | Clasificación de la futura IA de sugerencia de huecos |
| ENS | Aplicabilidad en sistemas relacionados con el sector público |

En el laboratorio se utilizarán exclusivamente datos ficticios.

Justificación personal de aplicabilidad normativa:
[PENDIENTE DE REDACTAR POR E018]

## 3. Organización y responsabilidades

| Actividad | Autor | Revisor | Tech Lead |
|---|---|---|---|
| Elaboración de requisitos | R | C | A |
| Implementación | R/A | C | I |
| Revisión de PR | C | R/A | I |
| Ejecución de pruebas | R/A | C | I |
| Revisión del Plan ACS | R | C | A |
| Gestión de riesgos | R | C | A |

R: responsable.
A: responsable último.
C: consultado.
I: informado.

## 4. Objetivos de calidad

Pendiente del Lab 5: definición de SLI, SLO y presupuestos de error.

## 5. Estándares y Definition of Done

- Issue asociado al cambio.
- Rama independiente de main.
- Commits según Conventional Commits.
- Pull Request con descripción y evidencias.
- Pruebas de caracterización superadas.
- Pruebas unitarias superadas cuando estén implantadas.
- Ruff sin errores.
- Contratos de arquitectura cumplidos cuando estén implantados.
- Gates aplicables superados.
- Revisión humana y resolución de comentarios.
- Declaración del uso de IA actualizada.

## 6. Estrategia de pruebas

### Pirámide de pruebas

                    E2E
               Integración
            Caracterización
          Pruebas unitarias

| Tipo | Herramienta | Infraestructura |
|---|---|---|
| Unitarias | pytest y dobles | Sin Docker |
| Caracterización | pytest y cliente HTTP | PostgreSQL y Mailpit |
| Integración | pytest | Servicios del laboratorio |
| E2E | Pendiente | Entorno completo |

Cobertura y pruebas de mutación: pendientes del Lab 3.

## 7. Quality Gates

| Gate | Criterio | Umbral | Acción ante fallo | Responsable | Evidencia | Estado |
|---|---|---|---|---|---|---|
| G0 | Estilo, secretos y arquitectura | Todos los hooks superados | Bloquear commit | Autor | E12a, E12b | En implantación |
| G1 | Build, pruebas, SAST y SCA | Todos los checks superados | Bloquear merge | Autor y CI | E13a, E13b, E14a | En implantación |
| G2 | Quality Gate Sonar way | Passed | Bloquear merge | Autor y CI | SonarQube | En implantación |
| G3 | Revisión humana | 1 aprobación y conversaciones resueltas | Bloquear merge | Revisor | E14b, E14c | En implantación |
| G4 | Pendiente de concretar | Pendiente | Pendiente | Pendiente | Pendiente | Planificado |
| G5 | Pendiente de concretar | Pendiente | Pendiente | Pendiente | Pendiente | Planificado |
| G6 | Pendiente de concretar | Pendiente | Pendiente | Pendiente | Pendiente | Planificado |

### Estado de implantación de los Quality Gates — Lab 2

| Gate | Estado | Evidencias |
|---|---|---|
| G0 | Implantado | E12a y E12b |
| G1 | Implantado | E13a, E13b y E14a |
| G2 | Implantado | E13b y Quality Gate de main |
| G3 | Implantado | E14b y E14c |
| G4 | Planificado | Lab 4 |
| G5 | Planificado | Lab 3 |
| G6 | Planificado | Lab 5 |

### Referencias de verificación

- G0: evidencias E12a y E12b del directorio de evidencias.
- G1: [Pipeline de Trivy](https://github.com/xagallo-design/reservasalud/actions/runs/48367076379).
- G1: [Pipeline de Semgrep](https://github.com/xagallo-design/reservasalud/actions/runs/48363478249).
- G2: [Quality Gate de SonarCloud](https://sonarcloud.io/dashboard?id=xagallo-design_reservasalud&branch=main).
- G3: [PR de prueba de revisión obligatoria](https://github.com/xagallo-design/reservasalud/pull/35).
- [Índice de evidencias](../evidencias/lab2/INDICE.md).

## 8. Seguridad y cadena de suministro

### Plazos de remediación

| Severidad | Plazo |
|---|---|
| Crítica | 48 horas |
| Alta | 7 días |
| Media | Pendiente de confirmar en Tema 3 |
| Baja | Pendiente de confirmar en Tema 3 |

### Controles

| Control | Herramienta |
|---|---|
| SAST | Semgrep |
| SCA | Trivy |
| Detección de secretos | Gitleaks |
| Actualización de dependencias | Dependabot |
| Calidad estática | SonarQube Cloud |
| Gestión de vulnerabilidades | GitHub Security Advisories |
| Revisión humana | Pull Requests y CODEOWNERS |

## 9. Despliegue y gestión de cambios

Pendiente del Lab 4.

## 10. Observabilidad e incidentes

Pendiente del Lab 5.

## 11. Fiabilidad y resiliencia

Pendiente del Lab 5.

## 12. Métricas e informes

| Indicador | v0.9.0 | v1.0.0 |
|---|---:|---:|
| Líneas de código | 431 | Pendiente |
| Deuda técnica (minutos) | 36 | Pendiente |
| Ratio de deuda técnica | 0,3 % | Pendiente |
| Mantenibilidad | A | Pendiente |
| Vulnerabilidades | 7 | Pendiente |
| Security Hotspots | 0 | Pendiente |
| Duplicación | 0,0 % | Pendiente |
| Complejidad de reservar | 13 | Pendiente |
| Complejidad de cancelar | 5 | Pendiente |
| Hotspot servicio_citas.py | 240 | Pendiente |
| Hotspot main.py | 15 | Pendiente |
| Concentración del autor principal | 80 % | Pendiente |
| Conventional Commits | 26,67 % | Pendiente |

### Cálculo de deuda técnica

- Coste estimado de desarrollo: 431 × 30 = 12930 minutos.
- Deuda técnica: 36 minutos.
- Ratio calculado: (36 / 12930) × 100 = 0,2784 %.
- Ratio redondeado: 0,3 %.
- Calificación de mantenibilidad: A.

### Evidencias

- [E4: línea base SonarQube](../evidencias/lab2/E4_20261203T171103Z.txt)
- [E5: complejidad y hotspots](../evidencias/lab2/E5_20261206T210928Z.txt)

### Métricas finales del Lab 2 — v1.0.0

| Métrica | Línea base v0.9.0 | Resultado final v1.0.0 |
|---|---:|---:|
| Complejidad ciclomática máxima V(G) | 13 | 8 |
| Líneas de código (ncloc) | 431 | 405 |
| Vulnerabilidades | 7 | 0 |
| Security Hotspots | 0 | 0 |
| Duplicación | 0,0 % | 0,0 % |
| Deuda técnica | 36 min | 0 min |
| Ratio de deuda técnica | 0,3 % | 0,0 % |
| Calificación de mantenibilidad | A | A |
| Cobertura global | No medida | 94,7 % |
| Pruebas de caracterización superadas | No medida | 31 |
| Pruebas restantes superadas | No medida | 18 |
| Total de pruebas superadas | No medida | 49 |

### Cálculo de la deuda técnica

| Concepto | Línea base | Resultado final |
|---|---:|---:|
| Coste estimado por línea | 30 min | 30 min |
| Coste total de desarrollo | 12.930 min | 12.150 min |
| Coste total en horas | 215,5 h | 202,5 h |
| Coste total en jornadas de 8 horas | 26,9375 | 25,3125 |
| Deuda técnica | 36 min | 0 min |
| Ratio calculado | 0,2784 % | 0,0000 % |
| Ratio mostrado por SonarCloud | 0,3 % | 0,0 % |

### Variación de indicadores

| Indicador | Variación |
|---|---:|
| Reducción de complejidad máxima | 38,46 % |
| Reducción de líneas de código | 6,03 % |
| Reducción de vulnerabilidades | 100 % |
| Reducción de deuda técnica registrada | 100 % |

### Resultados de ejecución de pruebas

| Suite | Pruebas superadas | Tiempo |
|---|---:|---:|
| Suite completa | 49 | 4,27 s |
| Caracterización | 31 | 3,26 s |

### Fuentes de medición

- Ruff C901: complejidad máxima de 8 en validar_solicitud.
- Pytest: 49 pruebas superadas.
- SonarCloud: cobertura global del 94,7 %.
- [Panel de SonarCloud](https://sonarcloud.io/dashboard?id=xagallo-design_reservasalud&branch=main).
- [Índice de evidencias](../evidencias/lab2/INDICE.md).

## 13. Gestión de riesgos

| ID | Riesgo | Probabilidad propuesta | Impacto propuesto | Mitigación |
|---|---|---|---|---|
| R-01 | Concentración de conocimiento | Alta | Alto | Revisiones cruzadas y ADR |
| R-02 | Regresiones durante la refactorización | Alta | Alto | Pruebas de caracterización |
| R-03 | Exposición de datos | Alta | Alto | SQL parametrizado y SAST |
| R-04 | Dependencias vulnerables | Media | Alto | Trivy y Dependabot |
| R-05 | Acoplamiento a infraestructura | Alta | Medio | Puertos, adaptadores y dobles |

Justificación personal de la valoración de riesgos:
[PENDIENTE DE REDACTAR POR E018]

## 14. Mejora continua y revisión

Propuesta de revisión:

- Frecuencia: al finalizar cada laboratorio.
- Revisión extraordinaria: incidente o cambio arquitectónico relevante.
- Responsable de actualización: autor.
- Revisión: compañero asignado.
- Historial de cambios: Git, Pull Requests y tabla de versiones.
- Próxima actualización: cierre del Lab 2.
