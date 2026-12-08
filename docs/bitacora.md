# Bitácora del equipo

Proyecto integrador · Sistema inteligente de gestión de consultas (Centro Horizonte)
Desarrollo del 1 al 14 de diciembre de 2026 · Defensa el 15 de diciembre de 2026

## Integrantes y acuerdos

**Equipo:** Las Chicas Superpoderosas.

**Integrantes:** Deborah Lalinde, Florencia Carrión y Romina Castro.

**Responsabilidades iniciales:** el trabajo se divide en tres bloques de carga pareja, unas 28 horas cada uno. Los bloques se asignaron en la reunión del 3 de diciembre según el personaje de Las Chicas Superpoderosas que había elegido cada integrante: cada una tomó el bloque del color de su personaje (Florencia, Burbuja, celeste: bloque A; Romina, Bombón, naranja: bloque B; Deborah, Bellota, verde: bloque C). Como los tres bloques tienen carga pareja, cualquier asignación mantenía el equilibrio. El detalle está en la entrada del 3 de diciembre.

| Bloque | Contenido | Entregables | Responsable |
|---|---|---|---|
| A · Procesador Python | Lectura del inbox y la configuración, estado JSON (`data/state.json`), validación del contrato, errores y reintentos | `processor.py`, `config.example.json`, comandos de ejecución en el README | Florencia |
| B · Workflow n8n y Gemini | Webhook y Respond to Webhook, lectura de `knowledge_base.md`, prompt con la política de estados, gemini-3.5-flash-lite, implementación de la mejora | `workflow.json` sin credenciales, decisiones del prompt en `diseno.md` | Romina |
| C · Pruebas y documentación | Esperados de las 12 consultas, tres casos propios o más, comprobaciones técnicas, comparación antes/después | `docs/pruebas.md`, `presentacion/README.md`, estructura del README | Deborah |

**Tareas compartidas:** cada integrante escribe su parte de `diseno.md` y registra sus sesiones y su uso de IA en esta bitácora. La elección de la mejora y los ensayos se hacen entre las tres.

**Revisión entre pares:** revisión cruzada de cada bloque. A revisa a B, B revisa a C y C revisa a A, mediante pull requests antes de integrar: Florencia revisa a Romina, Romina revisa a Deborah y Deborah revisa a Florencia.

**Coordinación:** reuniones de 15 minutos día por medio. Control de carga el 6 de diciembre: cada bloque informa las horas que le faltan y, si alguno no llega al 8, se reparte. Quien se traba más de un día, avisa. Las consultas por fuera de las reuniones son a demanda: contesta la integrante que esté disponible.

## Resumen del uso de IA

Tabla resumen de las herramientas de IA usadas en el proyecto. El detalle de cada uso y su verificación está en la entrada de la sesión correspondiente.

| Fecha | Herramienta | Para qué se usó | Cómo se verificó | Qué se corrigió o descartó |
|---|---|---|---|---|
| 30/11 | Claude | Borrador del plan de trabajo | Contraste con la diapositiva de la consigna y los proyectos anteriores del curso | Cuenta de n8n Cloud (la consigna pide n8n local en Docker) |
| 01/12 | Claude | Plan por tarea a partir de las consignas oficiales | Contraste con las tareas 0 a 6 y el starter v0.3.0 | Asignación de personas a los bloques, todavía no acordada |
| 01/12 | Gemini | Infografías: cronograma, distribución de bloques y mapa de la entrega | Revisión contra `Infografias/Texto correcto de las infografias.md` | Se descartaron; en su lugar se usó la presentación de división de roles hecha con Claude (`Presentacion/Roles del equipo.pptx`) |
| 01/12 | Claude | Borrador de `docs/diseno.md` v1 | Pendiente de revisión del equipo | [A completar] |
| 02/12 | Claude y ChatGPT | Reparto técnico: tareas que conlleva cada rol (hecho con Claude, revisado con ChatGPT) | Revisión con ChatGPT y confirmación en la reunión del 3/12 | Ninguno: se adoptó tal cual |
| 02/12 | Gemini Notebook | Infografía preliminar de organización de roles, usada solo como referencia básica del reparto (colores) | No se usó su contenido | Ninguno |
| 02/12 | Claude | Borradores de `ia_responsable.md`, `README.md`, `pruebas.md`, `presentacion/README.md` y esqueletos de `processor.py` y `workflow.json` | Pendiente de revisión de cada responsable de bloque | [A completar] |
| 05/12 | Claude | Revisión de los resultados esperados de las 12 consultas y propuesta de casos propios | Contraste con `knowledge_base.md` y la política de la especificación técnica | Se descartó el caso de asesoramiento migratorio; los casos propios finales los definió el equipo |
| 06/12 | ChatGPT | Preparación del entorno local y configuración de n8n | Salida de Docker en la terminal y acceso a n8n desde el navegador | Se descartó la configuración del asistente integrado de n8n |
| 06/12 | ChatGPT | Construcción del workflow y lectura de la base de conocimiento | Contraste con compose.yaml y comprobación de la existencia del archivo | Se corrigió la ruta de acceso al archivo dentro de Docker |
| 06/12 | ChatGPT | Conexión con Gemini y elaboración del prompt inicial | Prueba directa de la API mediante curl y contraste con la especificación técnica | Se reemplazó la clave inválida por una generada en Google AI Studio |
| 06/12 | ChatGPT | Pruebas del workflow, interpretación de errores y ajuste de la respuesta JSON | Ejecuciones reales en n8n y respuestas HTTP obtenidas en VS Code | Se corrigió la expresión de Respond to Webhook y se detectó un error de clasificación pendiente de mejora |
| 06/12 | ChatGPT | Revisión cruzada de los casos propios del bloque C | Contraste con docs/pruebas.md y la especificación técnica | Se propuso agregar una consulta fuera de alcance, pendiente de aprobación del equipo |

## Registro de trabajo

### 30 de noviembre de 2026 · Organización previa

- **Fecha y participantes:** 30/11/2026. Deborah.
- **Propósito de la sesión:** organizar el proyecto final a partir de la consigna presentada en la clase de presentación del integrador.
- **Cambios realizados y evidencia asociada:** primera versión del plan de trabajo (`Tareas del Proyecto/Plan de trabajo - Proyecto final.docx`) con el flujo Consultas → Python → n8n → Gemini → Resultado y una división en tres bloques.
- **Decisiones y motivos:** repartir el trabajo técnico en tres bloques parejos, de modo que las tareas de coordinación se sumen y no reemplacen trabajo técnico; así todas participan de forma activa y nadie queda recargada.
- **Dificultades y cómo se investigaron:** [A completar]
- **Uso de IA o ayuda externa y cómo se verificó:** se usó Claude para redactar el borrador del plan. Se contrastó con la diapositiva de la consigna y con los proyectos anteriores del curso (Python, n8n, Docker).
- **Material generado que se corrigió o descartó y motivo:** se descartó la creación de una cuenta de n8n Cloud prevista en el borrador, porque luego se confirmó que la consigna pide n8n local en Docker.
- **Próximos pasos y responsables:** detallar el plan tarea por tarea a partir de las consignas (tareas 0 a 6 y starter v0.3.0) y compartirlo con el equipo (las tres).

### 1 de diciembre de 2026 · Lectura de las consignas y plan por tarea

- **Fecha y participantes:** 01/12/2026. Deborah.
- **Propósito de la sesión:** leer las consignas oficiales (tareas 0 a 6 en la plataforma y starter v0.3.0) y organizar el plan por tarea a partir de ellas.
- **Cambios realizados y evidencia asociada:**
  - Lectura de `especificacion_tecnica.md`, `criterios_evaluacion.md`, `guia_de_inicio.md` y las tareas 0 a 6.
  - Plan de trabajo por tarea: calendario de plazos internos por tarea, recorrido de una consulta, los tres estados (`resolved`, `needs_review` y `error`) y bloques "a definir".
  - Tres infografías para el equipo (`Infografias/`): cronograma, distribución de bloques y mapa de la entrega, con una versión clara y tres opciones de estilo.
- **Decisiones y motivos:**
  - Se usa n8n 2.46.5 local en Docker y gemini-3.5-flash-lite, como indican la especificación y la guía de inicio del starter. Python solo con la biblioteca estándar.
  - La asignación de bloques queda para una decisión del equipo (2/12), para que cada integrante elija con información completa.
  - Plazos internos con margen antes de la defensa: esperados previos el 5/12, control de carga el 6/12 y construcción terminada el 8/12, porque la plataforma no fija fechas por tarea.
  - La bitácora y el diseño se priorizan desde el primer día, porque bitácora, proceso y decisiones valen 45 de los 100 puntos.
- **Dificultades y cómo se investigaron:** las tareas de la plataforma no traen fechas. Se tomaron el período del 1 al 14 y la defensa del 15 de la presentación del integrador y se repartieron las tareas en ese rango.
- **Uso de IA o ayuda externa y cómo se verificó:** Claude ayudó a armar el plan por tarea a partir de las consignas oficiales. Gemini generó las infografías. Se escribió un texto de referencia (`Infografias/Texto correcto de las infografias.md`) para revisar cada imagen contra las consignas y el plan.
- **Material generado que se corrigió o descartó y motivo:** se descartaron las infografías de Gemini; en su lugar se usó la presentación de división de roles hecha con Claude (`Presentacion/Roles del equipo.pptx`). Motivo: [A completar]. Se quitó del plan la asignación de personas a los bloques, porque todavía no estaba acordada.
- **Próximos pasos y responsables:** reunión del equipo para asignar los bloques A, B y C y empezar `docs/diseno.md` v1 (las tres, 2/12). Preparar el entorno (Tarea 1, 2 al 3/12).

### 1 de diciembre de 2026 · Primera sesión del equipo: lectura de la consigna y organización

- **Fecha y participantes:** 01/12/2026. Deborah, Florencia y Romina.
- **Propósito de la sesión:** leer la consigna en equipo para empezar a discutir el diseño, estudiar los archivos del starter (ZIP `utec_integrador_starter_v0.3.0`) e identificar qué partes componen el sistema y cómo repartirlas.
- **Cambios realizados y evidencia asociada:**
  - Lectura conjunta de la consigna (Tarea 0) y de los archivos del starter: `README.md`, `guia_de_inicio.md`, `especificacion_tecnica.md`, `criterios_evaluacion.md`, `compose.yaml`, `http_client.py`, `inbox/`, `knowledge/knowledge_base.md` y `plantillas/`.
  - Identificación de las partes del sistema: procesador en Python, workflow de n8n con Gemini, y pruebas y documentación.
  - Borrador de `docs/diseno.md` v1 siguiendo la plantilla: problema y alcance, recorrido de una consulta con diagrama, responsabilidades de Python, n8n y Gemini, decisiones con su alternativa descartada, los casos de la Tarea 0 con consultas reales del inbox y bloques A, B y C sin responsables. Quedaron marcados como [A decidir] el tope de reintentos, la pausa entre consultas por la cuota de Gemini y la temperatura del modelo.
- **Decisiones y motivos:** [A completar]
- **Dificultades y cómo se investigaron:** [A completar]
- **Uso de IA o ayuda externa y cómo se verificó:** el borrador de `diseno.md` se generó con Claude a partir de la plantilla, la especificación técnica y los criterios. Qué revisó o cambió el equipo: [A completar]
- **Material generado que se corrigió o descartó y motivo:** [A completar]
- **Próximos pasos y responsables:** [A completar]

### 2 de diciembre de 2026 · Recursos de IA responsable y detalle de cada bloque

- **Fecha y participantes:** 02/12/2026. Deborah, Florencia y Romina.
- **Propósito de la sesión:** estudiar la carpeta de recursos para empezar un documento Markdown sobre el uso responsable de IA en el proyecto, detallar qué implica cada bloque de trabajo antes de asignarlos y comenzar las bases de todos los documentos entregables.
- **Cambios realizados y evidencia asociada:**
  - Estudio de la carpeta de recursos sobre IA responsable.
  - Borrador de `docs/ia_responsable.md`: sigue los cuatro aspectos del recurso (datos; herramientas y procesos; seguridad y privacidad; funcionalidades y limitaciones), usa ejemplos reales del inbox y de la base de conocimiento (por ejemplo, la consulta 012 es ambigua porque hay tres cursos con distinta duración) y cierra con una tabla de 12 riesgos. Como el sistema todavía no está construido, ninguna medida figura como implementada: todas están como "Prevista", y las partes que dependen de las pruebas quedan para completar.
  - Detalle de cada bloque: no solo la división general, sino las tareas que conlleva cada rol.
  - Bases de todos los entregables, con la estructura del repositorio que pide la Tarea 6 (carpeta `Entrega/`):
    - `README.md` con las secciones que pide la consigna y marcas "[A completar]".
    - `docs/pruebas.md` a partir de la plantilla del starter.
    - `presentacion/README.md` con el guion de las tres demostraciones (consulta resuelta, derivada y fallo técnico recuperado).
    - `processor.py` como esqueleto: las funciones que pide la especificación (configuración, estado, pendientes, validación, envío a n8n) con su explicación y un TODO, sin implementar.
    - `workflow.json` como JSON válido sin nodos, que se reemplazará por la exportación real de n8n.
    - Archivos del starter (`compose.yaml`, `http_client.py`, `config.example.json`, `knowledge/`, `inbox/`) y `.gitignore` para que nunca se suban `config.json`, el archivo de estado, claves ni copias de n8n.
- **Decisiones y motivos:**
  - Se decidió documentar el uso responsable de IA en un archivo propio desde el inicio, porque la colaboración y el uso de IA se evalúan con evidencia del proceso y no con declaraciones generales.
  - Se crean bases para todos los entregables desde el inicio, para que cada bloque complete un archivo que ya existe y la estructura coincida con la lista de la Tarea 6.
  - El repositorio vive en GitHub como carpeta común: solo n8n corre en Docker (con el `compose.yaml` del starter) y Python se ejecuta afuera, según la guía de inicio.
  - Los roles todavía no se asignaron. Primero se detalló qué implica cada uno para poder elegir con información completa.
- **Dificultades y cómo se investigaron:** la asignación de roles prevista para el 2/12 se pasó a la reunión del 3/12.
- **Uso de IA o ayuda externa y cómo se verificó:** el reparto técnico (qué tareas conlleva cada rol, además de la estructura general) se hizo con Claude y se revisó con ChatGPT. Gemini Notebook generó la infografía preliminar de organización de roles. Claude generó además los borradores de `ia_responsable.md`, `README.md`, `pruebas.md`, `presentacion/README.md` y los esqueletos de `processor.py` y `workflow.json`. Todo queda como borrador: se revisará en la reunión del 3/12 contra la consigna y la especificación técnica.
- **Material generado que se corrigió o descartó y motivo:** pendiente. Las modificaciones a la propuesta de la IA se definen en la reunión del 3/12 y se registran en esa entrada.
- **Próximos pasos y responsables:** reunión del 3/12 para establecer el reparto de los bloques A, B y C y hacer las modificaciones correspondientes al detalle de roles y a los borradores (las tres). Publicar el repositorio en GitHub y sumar a las otras dos integrantes como colaboradoras. Antes del 14/12, integrar el análisis de `ia_responsable.md` en la sección correspondiente de `docs/diseno.md`, porque la consigna lo pide ahí. Revisar en equipo el borrador de `docs/diseno.md` v1 y preparar el entorno (Tarea 1).

### 3 de diciembre de 2026 · Reunión de reparto de bloques

- **Fecha y participantes:** 03/12/2026. Deborah, Florencia y Romina.
- **Propósito de la sesión:** establecer el reparto de los bloques de trabajo y revisar el detalle de roles propuesto con ayuda de IA.
- **Cambios realizados y evidencia asociada:** asignación de los bloques en la tabla de "Integrantes y acuerdos" de esta bitácora:
  - Bloque A · Procesador Python: Florencia.
  - Bloque B · Workflow n8n y Gemini: Romina.
  - Bloque C · Pruebas y documentación: Deborah.
- **Decisiones y motivos:** el reparto se hizo de acuerdo con el nombre del equipo, Las Chicas Superpoderosas (por la serie animada). Antes de repartir los bloques, cada integrante había elegido un personaje: Deborah es Bellota, Florencia es Burbuja y Romina es Bombón. La infografía preliminar "Organización y Distribución de Roles del Equipo" (generada con Gemini Notebook) usaba los colores celeste (rol A), naranja (rol B) y verde (rol C), así que cada una tomó el bloque del color de su personaje. Como los tres bloques tienen carga pareja (unas 28 horas cada uno), cualquier asignación mantiene el equilibrio entre las tres.
- **Dificultades y cómo se investigaron:** ninguna de las tres se decidía por un rol en particular, porque los tres bloques tienen carga pareja y todos interesaban. Para destrabar la decisión se optó por los colores de los personajes de Las Chicas Superpoderosas que cada una había elegido: cada integrante tomó el bloque del color de su personaje.
- **Uso de IA o ayuda externa y cómo se verificó:** el reparto técnico armado con Claude y revisado con ChatGPT el 2/12 se confirmó en la reunión, porque coincide con los bloques acordados según la consigna. La infografía preliminar de Gemini Notebook sirvió solo como referencia de colores para asignar los roles.
- **Material generado que se corrigió o descartó y motivo:** ninguno. La infografía preliminar de Gemini Notebook se usó solo como referencia básica del reparto (tres roles con sus colores), no por su contenido. El contenido de cada rol es el reparto técnico armado con Claude y revisado con ChatGPT, que se adoptó sin cambios. Evidencia: `Infografias/Organizacion de roles - preliminar.pdf` y `Presentacion/Roles del equipo.pptx`.
- **Próximos pasos y responsables:** cada integrante comienza su bloque. Revisión cruzada: Florencia revisa a Romina, Romina revisa a Deborah y Deborah revisa a Florencia. Sumar a Florencia y Romina como colaboradoras del repositorio de GitHub (Deborah), que quedó publicado el 4/12. Preparar el entorno (Tarea 1, las tres). Esperados previos de las 12 consultas para el 5/12 (Deborah, bloque C).

###Viernes 4 de diciembre de 2026

-**Fecha y participantes:** Viernes 4/12/2026. Florencia Carrión.

-**Propósito de la sesin**: Iniciar el desarrollo del módulo processor.py, encargado de gestionar el procesamiento de las consultas y la comunicación con el Webhook de n8n.

-**Cambios realizados y evidencia asociada:**

Creación de la rama de trabajo florencia.

Creación del archivo processor.py con la estructura inicial de funciones.

Revisión de la especificación técnica para identificar las responsabilidades del módulo.

Primeros avances en la implementación de las funciones.

-**Decisiones y motivos:** Se decidió trabajar en una rama independiente para desarrollar y probar los cambios antes de integrarlos a la rama principal mediante un Pull Request.

Dificultades y cómo se investigaron: Fue necesario interpretar la estructura del proyecto y organizar las tareas de acuerdo con los requisitos de la especificación técnica. Se revisaron los archivos proporcionados como punto de partida.

Uso de IA o ayuda externa y cómo se verificó: Se utilizó ChatGPT como apoyo para comprender los requisitos, organizar el desarrollo y resolver dudas sobre Python. Las sugerencias se analizaron y se probaron en el entorno de trabajo.

Material generado que se corrigió o descartó y motivo: Se trabajó sobre el esqueleto inicial de processor.py, ajustando su estructura según las responsabilidades identificadas.

Próximos pasos y responsables: Continuar con la implementación y prueba de las funciones del módulo.

### 4 de diciembre de 2026 · Creación del repositorio en GitHub

- **Fecha y participantes:** 04/12/2026. Deborah (creación) y Florencia (control).
- **Propósito de la sesión:** crear el repositorio del proyecto en GitHub con la estructura de la Tarea 6 y verificar que estuviera completo.
- **Cambios realizados y evidencia asociada:** Deborah creó el repositorio `sistema-inteligente-de-consultas` en GitHub con el contenido de la carpeta `Entrega/` (README, `docs/`, `presentacion/`, archivos del starter, esqueletos de `processor.py` y `workflow.json`, `.gitignore`). Florencia lo revisó y confirmó que estaba completo. Se invitó a Florencia y a Romina como colaboradoras: Florencia aceptó el 4/12 y la invitación de Romina quedó pendiente. Evidencia: historial de commits y página de colaboradores del repositorio.
- **Decisiones y motivos:** el control lo hizo Florencia para que la revisión la hiciera una integrante distinta de quien subió los archivos, como en la revisión cruzada acordada.
- **Dificultades y cómo se investigaron:** [A completar]
- **Uso de IA o ayuda externa y cómo se verificó:** se siguieron los pasos que dio Claude para publicar el repositorio desde VS Code. Florencia verificó el resultado en GitHub.
- **Material generado que se corrigió o descartó y motivo:** ninguno.
- **Próximos pasos y responsables:** recordarle a Romina que acepte la invitación al repositorio (Deborah). Preparar el entorno (Tarea 1, las tres). Esperados previos de las 12 consultas (Deborah, bloque C).



### 5 de diciembre de 2026 · Inicio del bloque C (Deborah)

- **Fecha y participantes:** 05/12/2026. Deborah.
- **Propósito de la sesión:** comenzar el trabajo del bloque C · Pruebas y documentación.
- **Cambios realizados y evidencia asociada:** se abrió un espacio de trabajo con IA dedicado al bloque C, que funciona como guía de las tareas del rol y seguimiento de la ejecución de cada parte. Se revisaron los resultados esperados de las 12 consultas en `docs/pruebas.md` contra `knowledge/knowledge_base.md` y la especificación técnica. Se definieron tres casos propios con sus resultados esperados: `consulta_013` (becas para extranjeros residentes), `consulta_014` (convenios con empresas) y `consulta_015` (cupos reservados por inclusión), con sus archivos en `inbox/`. Se registró el entorno de pruebas: n8n 2.46.5, la versión que fija `compose.yaml`. Se agregaron los casos propios a la decisión 3 de `docs/diseno.md` y a `docs/ia_responsable.md`, donde además se sumó un riesgo nuevo (13): que el sistema responda "no" sobre becas o cupos por inclusión porque la base no los menciona.
- **Decisiones y motivos:** llevar el bloque C con una guía propia y un seguimiento por partes, para no perder de vista ninguno de sus entregables (esperados de las 12 consultas, casos propios, comprobaciones técnicas, comparación antes/después, `docs/pruebas.md` y `presentacion/README.md`). Los tres casos propios se eligieron para probar derivaciones que las 12 consultas públicas no cubren del todo: temas relacionados con el ingreso sobre los que la base no dice nada (013 y 015), donde el sistema no debe contestar "no hay", y un tema que la base reserva a gestión humana (014). La 013 lleva categoría `inscripciones` porque la beca es algo previo al curso, de la ventana de ingreso. Las pruebas se hacen con n8n 2.46.5 porque es la versión con la que se levanta y se corrige el proyecto.
- **Dificultades y cómo se investigaron:** distinguir cuándo una negación de la base permite responder y cuándo hay que derivar. Se resolvió con la política de la especificación técnica: una negación explícita sobre un tema dentro del alcance resuelve; "no hay información publicada" no confirma que algo no exista; y si una parte de la consulta no se puede responder, se deriva la consulta completa.
- **Uso de IA o ayuda externa y cómo se verificó:** se usa Claude como guía del rol y para el seguimiento de cada parte. Lo que proponga se contrasta con `knowledge/knowledge_base.md`, la especificación técnica y la rúbrica Hoy se verificó cada resultado esperado contra la sección de la base que lo respalda y contra la política de estados.
- **Material generado que se corrigió o descartó y motivo:** se descartó un caso propio propuesto por la IA (asesoramiento migratorio), porque no se relaciona con las condiciones de ingreso al curso; se reemplazó por la consulta sobre becas para extranjeros residentes. Se sumaron los casos de convenios con empresas y de cupos por inclusión.
- **Próximos pasos y responsables:** preguntas a discutir en equipo, que se registran en `docs/diseno.md` una vez decididas (las tres):
  - consulta_012 («¿Cuánto dura el curso?»): ¿se deriva por ambigua o se responde con las duraciones de los tres cursos? La política de la especificación indica derivar las consultas ambiguas.
  - consulta_007, 008, 009 y 010 tienen dos temas: ¿qué categoría principal lleva cada una y por qué? La especificación pide justificar la elección. La propuesta de la decisión 2 de `docs/diseno.md` (si se deriva, la categoría del tema que provoca la derivación) daría `calendario` en la 009, y `docs/pruebas.md` hoy dice `inscripciones`.
  - Casos propios consulta_013 (becas para residentes extranjeros), consulta_014 (convenios con empresas) y consulta_015 (cupos por inclusión): ¿se aprueban con los resultados esperados de `docs/pruebas.md`? En la 013, ¿se confirma la categoría `inscripciones`?

  6 de diciembre de 2026 · Preparación del entorno e inicio del bloque B (Romina)

•⁠  ⁠Fecha y participantes: 06/12/2026. Romina.
•⁠  ⁠Propósito de la sesión: preparar el entorno local e iniciar el desarrollo del bloque B · Workflow n8n y Gemini.
•⁠  ⁠Cambios realizados y evidencia asociada:
    * Apertura del repositorio sistema-inteligente-de-consultas desde Visual Studio Code.
    * Revisión del archivo compose.yaml para conocer la configuración del entorno.
    * Descarga e inicio de n8n mediante el comando docker compose up -d.
    * Creación del contenedor, la red y el volumen de Docker.
    * Acceso a n8n desde http://localhost:5678.
•⁠  ⁠Decisiones y motivos: mantener la versión 2.46.5 de n8n establecida en el starter, sin actualizarla ni modificar el archivo compose.yaml, para garantizar la compatibilidad entre los entornos de las integrantes y el entorno de evaluación.
•⁠  ⁠Dificultades y cómo se investigaron: durante la configuración inicial se intentó conectar un proveedor de inteligencia artificial desde el asistente de n8n, lo que generó errores de conexión. Se identificó que esta configuración no era necesaria para construir el workflow solicitado.
•⁠  ⁠Uso de IA o ayuda externa y cómo se verificó: se utilizó ChatGPT como apoyo para interpretar los comandos de Docker, comprender el entorno de n8n y orientar la configuración inicial. Se verificaron los resultados mediante la salida de la terminal de VS Code y el acceso efectivo a n8n desde el navegador.
•⁠  ⁠Material generado que se corrigió o descartó y motivo: se descartó la configuración del asistente de IA integrado en n8n, ya que la conexión con Gemini debía realizarse directamente desde un nodo del workflow.
•⁠  ⁠Próximos pasos y responsables: construir el workflow, configurar la lectura de la base de conocimiento y conectar Gemini (Romina).

6 de diciembre de 2026 · Construcción del workflow y lectura de la base de conocimiento (Romina)

•⁠  ⁠Fecha y participantes: 06/12/2026. Romina.
•⁠  ⁠Propósito de la sesión: construir el flujo de trabajo en n8n para recibir consultas y acceder a la documentación institucional del Centro Horizonte.
•⁠  ⁠Cambios realizados y evidencia asociada:
    * Creación del workflow en n8n.
    * Configuración del nodo Webhook con método POST, ruta consultas y respuesta mediante Respond to Webhook.
    * Incorporación del nodo Read/Write Files from Disk para leer knowledge_base.md.
    * Configuración de la ruta /files/knowledge/knowledge_base.md.
    * Incorporación del nodo Extract from File para convertir el contenido del archivo en texto y almacenarlo en el campo knowledge_base.
•⁠  ⁠Decisiones y motivos: utilizar nodos específicos para la lectura y extracción del archivo, manteniendo la base de conocimiento separada del prompt. De esta manera, el workflow puede consultar el contenido actualizado del archivo sin tener que modificar manualmente las instrucciones de Gemini.
•⁠  ⁠Dificultades y cómo se investigaron: se necesitó distinguir entre la ubicación del archivo dentro del repositorio y su ubicación dentro del contenedor de Docker. Se revisó compose.yaml y se comprobó la existencia del archivo mediante el comando find . -name "knowledge_base.md".
•⁠  ⁠Uso de IA o ayuda externa y cómo se verificó: se utilizó ChatGPT como guía para seleccionar y configurar los nodos de n8n. Las sugerencias se contrastaron con la configuración del archivo compose.yaml, la estructura del repositorio y la especificación técnica.
•⁠  ⁠Material generado que se corrigió o descartó y motivo: se utilizó la ruta interna del contenedor de Docker en lugar de la ruta relativa del repositorio, para permitir que n8n acceda a la base de conocimiento.
•⁠  ⁠Próximos pasos y responsables: configurar la conexión con Gemini, seleccionar el modelo requerido y elaborar el prompt según la política de estados (Romina).

6 de diciembre de 2026 · Conexión con Gemini y elaboración del prompt (Romina)

•⁠  ⁠Fecha y participantes: 06/12/2026. Romina.
•⁠  ⁠Propósito de la sesión: conectar Gemini al workflow y elaborar las instrucciones necesarias para clasificar y responder las consultas según la especificación técnica.
•⁠  ⁠Cambios realizados y evidencia asociada:
    * Incorporación del nodo Google Gemini mediante la operación Message a Model.
    * Generación de una API Key desde Google AI Studio y configuración de la credencial en n8n.
    * Selección del modelo gemini-3.5-flash-lite.
    * Lectura de especificacion_tecnica.md y README.md para elaborar el prompt inicial.
    * Configuración del prompt mediante expresiones dinámicas para incorporar la base de conocimiento, el identificador y la pregunta recibida.
    * Activación de las opciones Simplify Output y Output Content as JSON.
•⁠  ⁠Decisiones y motivos: utilizar exclusivamente la información de la base de conocimiento, respetar las categorías y los estados definidos en la especificación técnica y solicitar una respuesta JSON con los seis campos del contrato. Se incorporó una instrucción para evitar que las consultas puedan modificar las reglas del prompt. La API Key se guardó únicamente en las credenciales de n8n.
•⁠  ⁠Dificultades y cómo se investigaron: inicialmente, la conexión con Gemini devolvía el error Bad Request. Se realizó una consulta directa a la API de Google mediante curl desde la terminal de VS Code, que devolvió el error API_KEY_INVALID. Se identificó que era necesario generar una clave válida desde Google AI Studio. Después de hacerlo, n8n confirmó la conexión.
•⁠  ⁠Uso de IA o ayuda externa y cómo se verificó: se utilizó ChatGPT para orientar la configuración de Gemini, investigar el error de conexión y elaborar el borrador del prompt. Las instrucciones se contrastaron con la especificación técnica y el README. La conexión se verificó mediante la validación de la credencial en n8n.
•⁠  ⁠Material generado que se corrigió o descartó y motivo: se descartó la credencial inicial por no ser una clave válida de Google. El prompt se adaptó a los requisitos específicos del proyecto, evitando utilizar instrucciones genéricas que no respetaran el contrato JSON.
•⁠  ⁠Próximos pasos y responsables: configurar el nodo Respond to Webhook y realizar las primeras pruebas de ejecución completa (Romina).

6 de diciembre de 2026 · Pruebas de funcionamiento y corrección de errores (Romina)

•⁠  ⁠Fecha y participantes: 06/12/2026. Romina.
•⁠  ⁠Propósito de la sesión: comprobar el funcionamiento completo del workflow y verificar que la respuesta cumpla con el contrato JSON establecido en la especificación técnica.
•⁠  ⁠Cambios realizados y evidencia asociada:
    * Configuración del nodo Respond to Webhook para devolver una respuesta JSON.
    * Envío de consultas de prueba mediante el comando curl desde la terminal de VS Code.
    * Corrección de la ruta de acceso a la base de conocimiento.
    * Adaptación de la respuesta de Gemini mediante la expresión {{ JSON.parse($json.content.parts[0].text) }} para devolver directamente los seis campos requeridos.
    * Primera prueba exitosa (prueba_001): consulta sobre el contacto con el área administrativa. Se obtuvo HTTP 200, estado resolved, categoría institucion y una respuesta acorde con el ejemplo de la especificación técnica.
    * Segunda prueba (prueba_002): consulta sobre la disponibilidad de cursos presenciales en enero de 2027. Se obtuvo HTTP 200 y un JSON válido, pero Gemini asignó el estado resolved cuando correspondía needs_review.
•⁠  ⁠Decisiones y motivos: separar la comprobación técnica del workflow de la evaluación de la calidad de las respuestas. Conservar el prompt inicial sin modificaciones para establecer una línea de base que permita comparar los resultados antes y después de implementar la mejora.
•⁠  ⁠Dificultades y cómo se investigaron:
    * La primera solicitud devolvió HTTP 200, pero sin contenido. Se revisó el historial de ejecuciones de n8n y se inició una prueba del workflow completo.
    * Se obtuvo un error HTTP 500. Al revisar los nodos se identificó el mensaje No file(s) found. Se corrigió la ruta y se verificó el acceso al archivo mediante docker compose exec n8n ls -l /files/knowledge/knowledge_base.md.
    * Gemini devolvía información adicional que no formaba parte del contrato JSON. Se corrigió mediante la extracción y conversión del contenido de su respuesta.
    * Se detectó una clasificación incorrecta ante una consulta sobre disponibilidad futura de cursos, lo que representa una posible oportunidad de mejora del prompt.
•⁠  ⁠Uso de IA o ayuda externa y cómo se verificó: se utilizó ChatGPT para interpretar los errores, identificar sus posibles causas y proponer correcciones. Cada sugerencia técnica se comprobó mediante nuevas ejecuciones del workflow y la revisión de las respuestas obtenidas en la terminal. Los resultados se contrastaron con la especificación técnica y los esperados registrados en docs/pruebas.md.
•⁠  ⁠Material generado que se corrigió o descartó y motivo: se reemplazó la expresión inicial {{ $json }} del nodo Respond to Webhook porque devolvía información adicional de Gemini. Se mantuvo el prompt inicial para no alterar la línea de base antes de realizar las pruebas completas.
•⁠  ⁠Próximos pasos y responsables: publicar el workflow localmente, verificar la URL de producción, exportar el workflow sin credenciales, coordinar las pruebas con las compañeras y definir en equipo la mejora que se implementará.

6 de diciembre de 2026 · Revisión cruzada del bloque C (Romina)

•⁠  ⁠Fecha y participantes: 06/12/2026. Romina.
•⁠  ⁠Propósito de la sesión: revisar las consultas adicionales propuestas por Deborah y sus resultados esperados, de acuerdo con la responsabilidad de revisión cruzada asignada al bloque B.
•⁠  ⁠Cambios realizados y evidencia asociada:
    * Lectura de docs/pruebas.md y comprobación de la existencia de los 15 archivos de consultas en la carpeta inbox/.
    * Revisión de los casos propios sobre becas para extranjeros residentes, convenios empresariales y cupos reservados por inclusión.
    * Comparación de los resultados esperados con la política de estados de la especificación técnica.
    * Identificación de la ausencia de un caso que evalúe específicamente la categoría fuera_de_alcance.
    * Propuesta de una cuarta consulta propia sobre la renovación de un pasaporte.
    * Identificación de la coincidencia entre el error observado durante las pruebas del workflow y el comportamiento esperado de la consulta_011.
•⁠  ⁠Decisiones y motivos: considerar adecuados los tres casos adicionales propuestos y sugerir una cuarta consulta para ampliar la cobertura de las pruebas. El objetivo es comprobar que Gemini pueda diferenciar entre la falta de información sobre un tema institucional y una consulta completamente ajena al Centro Horizonte.
•⁠  ⁠Dificultades y cómo se investigaron: se observó que dos de las tres consultas adicionales evalúan situaciones similares de ausencia de información. Se revisaron las categorías permitidas en especificacion_tecnica.md para identificar escenarios que todavía no estaban contemplados.
•⁠  ⁠Uso de IA o ayuda externa y cómo se verificó: se utilizó ChatGPT como apoyo para analizar las consultas propuestas, contrastar sus resultados esperados con la especificación técnica e identificar posibles casos adicionales. Se revisó la correspondencia de las sugerencias con los requisitos del proyecto.
•⁠  ⁠Material generado que se corrigió o descartó y motivo: no se modificaron las consultas existentes ni los archivos del bloque C. La incorporación de una cuarta consulta quedó como propuesta para discutir con Deborah y el equipo.
•⁠  ⁠Próximos pasos y responsables: confirmar con Deborah la incorporación del caso fuera de alcance, completar el contraste con la base de conocimiento y coordinar las pruebas de la línea de base antes de implementar la mejora del workflow.

6 de diciembre de 2026 · Publicación y validación del workflow inicial (Romina)

•⁠  ⁠Fecha y participantes: 06/12/2026. Romina.
•⁠  ⁠Propósito de la sesión: publicar la primera versión funcional del workflow y comprobar su funcionamiento mediante la URL de producción.
•⁠  ⁠Cambios realizados y evidencia asociada:
    * Revisión de criterios_evaluacion.md y knowledge/knowledge_base.md.
    * Asignación del nombre Centro Horizonte - Gestión de consultas al workflow.
    * Publicación de la versión v1 - Linea de base.
    * Comprobación de la URL de producción http://127.0.0.1:5678/webhook/consultas mediante una solicitud POST con curl.
    * Prueba prueba_003: consulta sobre el costo de Programación Inicial. Se obtuvo HTTP 200, categoría cursos, estado resolved, respuesta correcta, motivo null y fuente cursos.
•⁠  ⁠Decisiones y motivos: conservar el prompt inicial y nombrar la versión como línea de base para facilitar la posterior comparación con la versión mejorada.
•⁠  ⁠Dificultades y cómo se investigaron: no se detectaron nuevos errores técnicos durante la publicación y la prueba de producción.
•⁠  ⁠Uso de IA o ayuda externa y cómo se verificó: se utilizó ChatGPT como apoyo para publicar el workflow e interpretar los resultados. Se comprobó el funcionamiento mediante una solicitud real desde VS Code y se contrastó la respuesta con la base de conocimiento y el contrato JSON.
•⁠  ⁠Material generado que se corrigió o descartó y motivo: ninguno durante esta etapa. Se mantuvo el prompt inicial sin modificaciones.
•⁠  ⁠Próximos pasos y responsables: exportar workflow.json, comprobar que no contenga claves, compartirlo con el equipo, realizar las pruebas completas de la línea de base y definir la mejora junto con las compañeras.

###Sábado 5 de diciembre de 2026

Fecha y participantes: Sábado 5/12/2026. Florencia Carrión.

Propósito de la sesión: Avanzar en la implementación de las funciones de configuración y persistencia del estado.

Cambios realizados y evidencia asociada:

Desarrollo de load_config() para cargar y validar el archivo de configuración.

Desarrollo de load_state() para recuperar los resultados guardados previamente.

Desarrollo de save_state() para guardar el estado actualizado en formato JSON.

Realización de pruebas para comprobar la carga de configuraciones, el manejo de archivos inexistentes y corruptos, y la escritura y actualización del archivo de estado.

Decisiones y motivos: Se decidió utilizar el modo de escritura "w" para guardar el diccionario completo del estado, ya que el programa actualiza los resultados existentes y necesita conservarlos. También se estableció que un archivo de estado corrupto debe generar un error visible y no sobrescribirse automáticamente.

Dificultades y cómo se investigaron: Surgieron dudas sobre los modos de apertura de archivos ("w" y "a"), el manejo de excepciones y la lectura de archivos JSON. Se revisó el funcionamiento de estas herramientas y se realizaron pruebas individuales.

Uso de IA o ayuda externa y cómo se verificó: Se utilizó ChatGPT como apoyo didáctico para comprender las funciones y las decisiones de implementación. Las propuestas se verificaron mediante pruebas ejecutadas en Python.

Material generado que se corrigió o descartó y motivo: Se utilizaron archivos JSON temporales para probar la lectura y escritura del estado. Se eliminaron al finalizar las pruebas para no incorporarlos al repositorio.

Próximos pasos y responsables: Florencia continuará con la identificación de consultas pendientes y la validación de las respuestas recibidas desde n8n.

  ### 6 de diciembre de 2026 · Preparación del entorno (Tarea 1) y aprobación de los casos propios

- **Fecha y participantes:** 06/12/2026. Deborah, Florencia y Romina.
- **Propósito de la sesión:** preparar y verificar el entorno local según `guia_de_inicio.md` (Tarea 1), revisar en equipo los casos propios propuestos por el bloque C y hacer la revisión cruzada del procesador (bloque A).
- **Cambios realizados y evidencia asociada:**
  - Entorno de Deborah, verificado en Windows (terminal de VS Code): Docker 29.8.1 con Docker Desktop en ejecución, Docker Compose v5.5.1 (la consigna pide v2 o más) y Python 3.15.2 (pide 3.11 o más).
  - Desde la carpeta del repositorio, `docker compose up -d --wait` descargó la imagen de n8n 2.46.5 (unos 109 s), creó la red `entrega_default` y el volumen `entrega_n8n_data`, y el contenedor `entrega-n8n-1` quedó en estado healthy. `docker compose ps` mostró el servicio `Up (healthy)` en `127.0.0.1:5678`.
  - `ls -l /files/knowledge/knowledge_base.md` dentro del contenedor encontró la base de conocimiento (3020 bytes). Prueba adicional: `touch /files/knowledge/prueba.txt` falló con "Read-only file system", lo que confirma que la base está montada en solo lectura, como indica `compose.yaml`.
  - Se creó la cuenta local (owner) de n8n en `localhost:5678` y la credencial "Google Gemini(PaLM) Api account" con una clave individual de Google AI Studio. La clave queda guardada solo dentro de n8n: no está en el código, en el repositorio ni en capturas. La prueba de conexión dio "Connection tested successfully".
  - Florencia y Romina también levantaron su entorno local. Las tres verificaron que su n8n corre la versión fijada en `compose.yaml` (imagen `docker.n8n.io/n8nio/n8n:2.46.5`), con `docker compose exec n8n n8n --version` y desde n8n en Help → About n8n. Con esto la Tarea 1 queda completa para las tres.
  - Se aprobaron los casos propios `consulta_013` (becas para extranjeros residentes), `consulta_014` (convenios con empresas) y `consulta_015` (cupos reservados por inclusión) con los resultados esperados de `docs/pruebas.md`, y la categoría `inscripciones` de la 013.
  - Se agregó un cuarto caso propio, `consulta_016`: «Soy extranjero, ¿cómo puedo validar mi título?». Resultado esperado: `needs_review`, categoría `fuera_de_alcance`. Se creó `inbox/consulta_016.txt` y se agregó su resultado esperado en `docs/pruebas.md`.
  - Se confirmaron los resultados esperados de las consultas 007 a 010 y 012 tal como están en `docs/pruebas.md`.
  - Romina (`romicastro46`) aceptó la invitación al repositorio de GitHub. Las tres integrantes figuran como colaboradoras, junto con Florencia (`florenciacarrion-art`).
  - Se actualizó `docs/diseno.md`: decisión 2 (categoría principal en consultas con varios temas) y decisión 3 (caso fuera de alcance `consulta_016`).
  - Revisión cruzada del bloque A: Deborah revisó `processor.py` de la rama `florencia` (5 commits) contra la especificación técnica y le pasó las observaciones a Florencia. Error que impide ejecutarlo: falta `from pathlib import Path`. Ajustes: mover o borrar la línea `#!/usr/bin/env python3`, procesar `consulta_*.txt` en orden con `sorted`, quitar el salto de línea final de la pregunta y sacar comentarios internos. Mejora opcional: guardar el estado en un archivo temporal y reemplazarlo con `os.replace`. Cumple: solo biblioteca estándar, no reenvía consultas finalizadas, reintenta las `error` una vez por ejecución, no sobrescribe un estado corrupto, valida los seis campos del contrato y guarda el estado después de cada consulta.
- **Decisiones y motivos:**
  - No se renombra ni se mueve la carpeta del repositorio, porque el nombre del volumen de n8n (`entrega_n8n_data`) sale del nombre de la carpeta. Si cambiara, n8n arrancaría con un volumen nuevo y vacío.
  - Se omitió la "licencia gratuita" que n8n ofrece al crear la cuenta: sus funciones (depuración avanzada, búsqueda de ejecuciones, carpetas) no hacen falta para la consigna, así las tres trabajan con el mismo n8n, y se evita enviar un correo a un tercero sin necesidad (minimización de datos).
  - No se actualiza n8n, aunque la interfaz muestra el aviso "Update (5 versions behind)". La consigna pide la versión 2.46.5 y, con la versión fija, las tres tienen el mismo entorno y los resultados son reproducibles; en el curso ya hubo problemas por diferencias de versión (2.49.7). Además, con Docker la versión no cambia desde la interfaz de n8n: solo cambia si se edita la etiqueta de la imagen en `compose.yaml` y se vuelve a levantar el contenedor, así que no se puede actualizar por accidente.
  - Se sumó un caso fuera de alcance porque ninguno de los casos propios probaba esa categoría. La revalidación de títulos es un trámite que no gestiona el Centro Horizonte y la base de conocimiento no lo menciona; además, la base aclara que la constancia del curso no equivale a un título universitario. El sistema tiene que derivarla sin inventar un procedimiento.
  - La `consulta_012` se deriva (`needs_review`) porque no dice de qué curso se trata y hay tres con duraciones distintas; la política de la especificación indica derivar las consultas ambiguas.
  - En las consultas con varios temas, la categoría principal es la del tema de la primera pregunta y la respuesta atiende todas las partes: `inscripciones` para la 007, 009 y 010, y `cursos` para la 008.
- **Dificultades y cómo se investigaron:** al revisar la rama de Florencia, `git diff main origin/florencia` mostraba como borrados la bitácora, el diseño y las consultas 013 a 016. Se investigó con `git log` y se vio que la rama había salido del primer commit (4/12) y no estaba actualizada con `main`: no había nada borrado. Para ver solo sus cambios se usó `git diff main...origin/florencia` (tres puntos), que mostró únicamente `processor.py`.
- **Uso de IA o ayuda externa y cómo se verificó:**
  - Claude guió los comandos del entorno paso a paso. Cada resultado se verificó con la salida real de la terminal (versiones, estado del contenedor y presencia de la base).
  - Claude ayudó en la revisión de `processor.py`: Deborah pegó el código y Claude lo contrastó con `especificacion_tecnica.md` y `http_client.py`. Deborah revisó la lista de observaciones antes de pasársela a Florencia.
  - Se usaron Claude y ChatGPT para dar formato al resultado esperado de los casos propios (estado, categoría, fuentes y motivo según el contrato de la especificación técnica). El equipo definió el contenido (qué preguntar y si corresponde responder o derivar) y verificó el formato contra `especificacion_tecnica.md` y `knowledge/knowledge_base.md`.
- **Material generado que se corrigió o descartó y motivo:** ninguno.
- **Próximos pasos y responsables:** Florencia y Romina agregan sus versiones y los problemas que hayan tenido al levantar el entorno [A completar: Florencia y Romina]. Florencia corrige `processor.py` según la revisión, actualiza su rama con `main` y abre un pull request hacia `main` (bloque A). Romina continúa con el workflow (bloque B) para el 8/12.
### 07/12/2026 — Romina (Bloque B)

•⁠  ⁠*Actividades realizadas:*
  - Actualización de la rama ⁠ romina-b-workflow ⁠ con los cambios de ⁠ main ⁠.
  - Resolución de conflictos durante la integración de las ramas.
  - Exportación de ⁠ workflow.json ⁠ correspondiente a la versión v1 (línea de base).
  - Revisión del archivo exportado para evitar la exposición de claves de API.
  - Actualización de la sección 7 de ⁠ docs/diseno.md ⁠, documentando los cinco nodos del workflow, la configuración de Gemini y las reglas del prompt inicial.

•⁠  ⁠*Decisiones tomadas y por qué:* se decidió conservar el prompt inicial para contar con una línea de base que permita comparar los resultados con la versión mejorada.

•⁠  ⁠*Dificultades y cómo se investigaron:* se presentaron conflictos durante la integración de las ramas de Git. Se revisaron los archivos y las diferencias entre versiones para preservar los aportes de todas las integrantes del equipo.

•⁠  ⁠*Uso de IA o ayuda externa y cómo se verificó:* se utilizó ChatGPT como apoyo para interpretar los comandos de Git, resolver conflictos y organizar la documentación técnica. Los resultados se verificaron mediante la terminal y la revisión de los archivos modificados.

•⁠  ⁠*Material generado que se corrigió o descartó y motivo:* se corrigieron los conflictos de integración y se documentaron las decisiones técnicas del workflow.

•⁠  ⁠*Próximos pasos y responsables:* Romina debe subir los cambios pendientes, verificar el pull request, coordinar la integración con Florencia y las pruebas con Deborah, implementar la mejora del prompt y documentar la comparación entre ambas versiones.


###Domingo 6 de diciembre de 2026

Fecha y participantes: Domingo 6/12/2026. Florencia Carrió

Propósito de la sesión: Completar la implementación de processor.py, integrar las funciones desarrolladas y realizar revisiones cruzadas del trabajo del equipo mediante Pull Requests.

Cambios realizados y evidencia asociada:

Desarrollo de list_pending() para identificar consultas nuevas y consultas que deben reintentarse por tener estado error.

Desarrollo de validate_response() para verificar que las respuestas de n8n cumplan con el contrato establecido.

Desarrollo de process_query() para enviar las consultas al Webhook, validar las respuestas y registrar errores técnicos o de validación.

Implementación de main() para coordinar la carga de configuración, recuperación del estado, procesamiento de consultas y guardado de resultados.

Preparación y envío de los cambios a GitHub mediante un Pull Request desde la rama florencia hacia main.

Revisión del Pull Request de Romin. Se verificaron los cambios y se consideró que estaban correctos. Se respondió el Pull Request y quedó pendiente que Romina realice la integración de sus cambios.

Revisión de mi Pull Request por parte de Deborah, quien realizó observaciones y solicitó algunas modificaciones, además de incorporar la bitácora al repositorio.

Decisiones y motivos: Se decidió separar las responsabilidades entre las funciones para facilitar su comprensión, prueba y mantenimiento. Se estableció que las consultas con estado resolved o needs_review no deben procesarse nuevamente, mientras que las que tienen estado error pueden reintentarse. También se realizaron revisiones cruzadas para verificar los aportes individuales antes de integrarlos a la rama principal.

Dificultades y cómo se investigaron: Se trabajó sobre la lógica de validación del contrato, el manejo de errores y la integración entre las funciones. Se revisó el archivo http_client.py para comprender qué errores ya eran gestionados por el transporte HTTP y evitar duplicar responsabilidades. Las observaciones recibidas durante la revisión del Pull Request permitieron identificar ajustes pendientes.

Uso de IA o ayuda externa y cómo se verificó: Se utilizó ChatGPT como apoyo para revisar la lógica, resolver dudas de implementación y preparar pruebas. Se contrastaron las sugerencias con la especificación técnica y el código existente. También se recibió retroalimentación de las compañeras mediante la revisión de Pull Requests.

Material generado que se corrigió o descartó y motivo: Se descartaron archivos temporales utilizados durante las pruebas. Se mantuvieron los cambios correspondientes al módulo processor.py y se prepararon para revisión mediante Pull Request. Se incorporaron las observaciones recibidas para continuar ajustando la entrega.

Próximos pasos y responsables:

Florencia: realizar las correcciones solicitadas por Deborah, completar y subir la bitácora y actualizar el Pull Request.

Romina: integrar los cambios de su rama luego de la revisión.

Deborah: continuar con la revisión del Pull Request de Florencia una vez actualizados los cambios

## Lunes 7 de diciembre de 2026

- **Fecha y participantes:** Lunes 7/12/2026. Florencia Carrión.
- **Propósito de la sesión:** Realizar las correcciones solicitadas durante la revisión del Pull Request de `processor.py` y actualizar la bitácora con el registro del trabajo realizado.
- **Cambios realizados y evidencia asociada:**
  - Se agregó la importación de `Path` al inicio de `processor.py`, necesaria para trabajar con las rutas de los archivos.
  - Se modificó `list_pending()` para utilizar `sorted(inbox.glob("consulta_*.txt"))`, asegurando que las consultas se procesen en un orden predecible y que se seleccionen los archivos correspondientes.
  - Se modificó la lectura del contenido de cada consulta utilizando `question = file.read().strip()`, para eliminar espacios en blanco y saltos de línea al inicio o al final del texto antes de enviarlo al Webhook.
  - Se actualizó el archivo `bitacora.md` incorporando las actividades realizadas durante las distintas jornadas y las revisiones cruzadas del equipo.
- **Decisiones y motivos:** Se decidió ordenar alfabéticamente los archivos de entrada para mantener un procesamiento consistente. También se incorporó `.strip()` para evitar enviar saltos de línea innecesarios al Webhook.
- **Dificultades y cómo se investigaron:** Las observaciones de la revisión permitieron detectar detalles que faltaban en la implementación, como la importación de `Path` y la normalización del texto leído desde los archivos. Se revisó el código y se realizaron los ajustes correspondientes.
- **Uso de IA o ayuda externa y cómo se verificó:** Se utilizó ChatGPT como apoyo para comprender las observaciones recibidas, realizar las correcciones y redactar la documentación. Los cambios se contrastaron con los comentarios del Pull Request y los requisitos del proyecto.
- **Material generado que se corrigió o descartó y motivo:** Se corrigió el código de `processor.py` a partir de las observaciones de la revisión. También se actualizó la bitácora para mantener documentado el proceso de desarrollo.
- **Próximos pasos y responsables:** Florencia actualizará el Pull Request con las correcciones realizadas y dejará los cambios disponibles para una nueva revisión de Deborah. Queda completar el documento diseno.md y escribir los comandos de ejecucion en el README por parte de Florencia.
