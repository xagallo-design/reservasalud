He leído la política de uso de IA de la asignatura.

# Declaración de uso de IA · Lab 2 · E018

En este documento destaco dos incidencias técnicas
en las que utilicé inteligencia artificial como apoyo
para resolver errores durante el laboratorio.


## Entrada 1

- **Herramienta:** ChatGPT (OpenAI).

- **Prompt (literal, copiado tal cual):**
  Reconstrucción de la consulta: Me aparece un error
  en el Quality Gate de SonarCloud relacionado con
  las credenciales de PostgreSQL. ¿Cómo puedo
  solucionarlo desde Ubuntu?

- **Código recibido (el fragmento, o la ruta del archivo donde está):**
  src/citas_api/api/app.py

- **Dónde lo usé (parte, archivo o pregunta):**
  Parte I, configuración y comprobación del Gate G2.

- **Propósito (para qué lo necesitaba):**
  Necesitaba identificar por qué fallaba el Quality
  Gate y solucionar el problema de seguridad.

- **Qué hace (con mis palabras; línea a línea si es corto):**
  La solución consiste en obtener la configuración
  de PostgreSQL mediante la variable de entorno
  DATABASE_URL, evitando tener una contraseña
  escrita directamente en el código.

  Comprobé que la aplicación seguía funcionando
  correctamente después del cambio.

- **Evidencia de ejecución:**
  Issue 37 del repositorio y análisis final de
  SonarCloud con cero vulnerabilidades registradas.

## Entrada 2

- **Herramienta:** ChatGPT (OpenAI).

- **Prompt (literal, copiado tal cual):**
  Reconstrucción de la consulta: GitHub no me deja
  fusionar el Pull Request aunque las comprobaciones
  han terminado correctamente. ¿Cómo puedo
  identificar y solucionar el problema?

- **Código recibido (el fragmento, o la ruta del archivo donde está):**
  Comandos de GitHub CLI para consultar las
  comprobaciones y el estado del Pull Request.

- **Dónde lo usé (parte, archivo o pregunta):**
  Parte I, configuración de la protección de
  la rama main y comprobación del Gate G3.

- **Propósito (para qué lo necesitaba):**
  Necesitaba averiguar por qué GitHub mantenía
  bloqueada la fusión del Pull Request.

- **Qué hace (con mis palabras; línea a línea si es corto):**
  Revisé las comprobaciones obligatorias de la
  rama main y encontré que uno de los nombres
  estaba configurado incorrectamente.

  Corregí el nombre para que coincidiera con
  el job correspondiente de GitHub Actions,
  manteniendo las protecciones de la rama.

- **Evidencia de ejecución:**
  Pull Request 36 y configuración de las reglas
  de protección de la rama main.

  https://github.com/xagallo-design/reservasalud/pull/36
