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
| 04/12 | Claude | Pasos para publicar el repositorio desde VS Code | Florencia verificó el resultado en GitHub | Ninguno |
| 04/12 | ChatGPT | Bloque A: comprender los requisitos, organizar el desarrollo y dudas de Python | Sugerencias analizadas y probadas en el entorno de trabajo | Se ajustó el esqueleto inicial de `processor.py` |
| 05/12 | ChatGPT | Bloque A: apoyo didáctico para `load_config`, `load_state` y `save_state` | Pruebas ejecutadas en Python | Archivos JSON temporales de prueba eliminados |
| 05/12 | Claude | Revisión de los resultados esperados de las 12 consultas y propuesta de casos propios | Contraste con `knowledge_base.md` y la política de la especificación técnica | Se descartó el caso de asesoramiento migratorio; los casos propios finales los definió el equipo |
| 06/12 | Claude | Comandos del entorno (Tarea 1) y revisión de `processor.py` | Salida real de la terminal; Deborah revisó las observaciones contra la especificación | Ninguno |
| 06/12 | Claude y ChatGPT | Formato del resultado esperado de los casos propios | Contraste con la especificación técnica y la base de conocimiento | Ninguno: el contenido lo definió el equipo |
| 06/12 | ChatGPT | Bloque A: lógica de `processor.py`, dudas de implementación y pruebas | Contraste con la especificación técnica y el código existente | Archivos temporales de prueba descartados |
| 06/12 | ChatGPT | Preparación del entorno local y configuración de n8n | Salida de Docker en la terminal y acceso a n8n desde el navegador | Se descartó la configuración del asistente integrado de n8n |
| 06/12 | ChatGPT | Construcción del workflow y lectura de la base de conocimiento | Contraste con compose.yaml y comprobación de la existencia del archivo | Se corrigió la ruta de acceso al archivo dentro de Docker |
| 06/12 | ChatGPT | Conexión con Gemini y elaboración del prompt inicial | Prueba directa de la API mediante curl y contraste con la especificación técnica | Se reemplazó la clave inválida por una generada en Google AI Studio |
| 06/12 | ChatGPT | Pruebas del workflow, interpretación de errores y ajuste de la respuesta JSON | Ejecuciones reales en n8n y respuestas HTTP obtenidas en VS Code | Se corrigió la expresión de Respond to Webhook y se detectó un error de clasificación pendiente de mejora |
| 06/12 | ChatGPT | Revisión cruzada de los casos propios del bloque C | Contraste con docs/pruebas.md y la especificación técnica | Se propuso agregar una consulta fuera de alcance, pendiente de aprobación del equipo |
| 07/12 | Claude | Ramas, conflicto del pull request #2 y explicación de `processor.py` | Página del pull request #2; código de la rama `florencia` y especificación técnica | Ninguno |
| 07/12 | ChatGPT | Bloque B: comandos de Git, resolución de conflictos y documentación técnica | Terminal y revisión de los archivos modificados | Conflictos de integración corregidos |
| 07/12 | ChatGPT | Bloque A: comprender las observaciones de la revisión y corregir `processor.py` | Contraste con los comentarios del pull request y los requisitos | `processor.py` corregido según la revisión |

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

### 1 de diciembre de 2026 · Lectura de las consignas, plan por tarea y primera sesión del equipo

- **Fecha y participantes:** 01/12/2026. Deborah (lectura de las consignas y plan por tarea) y sesión del equipo con Deborah, Florencia y Romina.
- **Propósito de la sesión:** leer las consignas oficiales (tareas 0 a 6 en la plataforma y starter v0.3.0) y organizar el plan por tarea a partir de ellas. En equipo, leer la consigna para empezar a discutir el diseño, estudiar los archivos del starter (ZIP `utec_integrador_starter_v0.3.0`) e identificar qué partes componen el sistema y cómo repartirlas.
- **Cambios realizados y evidencia asociada:**
  - Lectura de `especificacion_tecnica.md`, `criterios_evaluacion.md`, `guia_de_inicio.md` y las tareas 0 a 6.
  - Plan de trabajo por tarea: calendario de plazos internos por tarea, recorrido de una consulta, los tres estados (`resolved`, `needs_review` y `error`) y bloques "a definir".
  - Tres infografías para el equipo (`Infografias/`): cronograma, distribución de bloques y mapa de la entrega, con una versión clara y tres opciones de estilo.
  - Lectura conjunta de la consigna (Tarea 0) y de los archivos del starter: `README.md`, `guia_de_inicio.md`, `especificacion_tecnica.md`, `criterios_evaluacion.md`, `compose.yaml`, `http_client.py`, `inbox/`, `knowledge/knowledge_base.md` y `plantillas/`.
  - Identificación de las partes del sistema: procesador en Python, workflow de n8n con Gemini, y pruebas y documentación.
  - Borrador de `docs/diseno.md` v1 siguiendo la plantilla: problema y alcance, recorrido de una consulta con diagrama, responsabilidades de Python, n8n y Gemini, decisiones con su alternativa descartada, los casos de la Tarea 0 con consultas reales del inbox y bloques A, B y C sin responsables. Quedaron marcados como [A decidir] el tope de reintentos, la pausa entre consultas por la cuota de Gemini y la temperatura del modelo.
- **Decisiones y motivos:**
  - Se usa n8n 2.46.5 local en Docker y gemini-3.5-flash-lite, como indican la especificación y la guía de inicio del starter. Python solo con la biblioteca estándar.
  - La asignación de bloques queda para una decisión del equipo (2/12), para que cada integrante elija con información completa.
  - Plazos internos con margen antes de la defensa: esperados previos el 5/12, control de carga el 6/12 y construcción terminada el 8/12, porque la plataforma no fija fechas por tarea.
  - La bitácora y el diseño se priorizan desde el primer día, porque bitácora, proceso y decisiones valen 45 de los 100 puntos.
  - [A completar: decisiones de la sesión del equipo]
- **Dificultades y cómo se investigaron:** las tareas de la plataforma no traen fechas. Se tomaron el período del 1 al 14 y la defensa del 15 de la presentación del integrador y se repartieron las tareas en ese rango. [A completar: dificultades de la sesión del equipo]
- **Uso de IA o ayuda externa y cómo se verificó:** Claude ayudó a armar el plan por tarea a partir de las consignas oficiales. Gemini generó las infografías. Se escribió un texto de referencia (`Infografias/Texto correcto de las infografias.md`) para revisar cada imagen contra las consignas y el plan. El borrador de `diseno.md` se generó con Claude a partir de la plantilla, la especificación técnica y los criterios. Qué revisó o cambió el equipo: [A completar]
- **Material generado que se corrigió o descartó y motivo:** se descartaron las infografías de Gemini; en su lugar se usó la presentación de división de roles hecha con Claude (`Presentacion/Roles del equipo.pptx`). Motivo: [A completar]. Se quitó del plan la asignación de personas a los bloques, porque todavía no estaba acordada. [A completar: material del borrador de `diseno.md`]
- **Próximos pasos y responsables:** reunión del equipo para asignar los bloques A, B y C y empezar `docs/diseno.md` v1 (las tres, 2/12). Preparar el entorno (Tarea 1, 2 al 3/12).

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

### 4 de diciembre de 2026 · Creación del repositorio en GitHub e inicio del procesador

- **Fecha y participantes:** 04/12/2026. Deborah (creación del repositorio), Florencia (control del repositorio e inicio del bloque A).
- **Propósito de la sesión:** crear el repositorio del proyecto en GitHub con la estructura de la Tarea 6 y verificar que estuviera completo. Iniciar el desarrollo de `processor.py`, encargado de gestionar el procesamiento de las consultas y la comunicación con el webhook de n8n (bloque A).
- **Cambios realizados y evidencia asociada:**
  - Deborah creó el repositorio `sistema-inteligente-de-consultas` en GitHub con el contenido de la carpeta `Entrega/` (README, `docs/`, `presentacion/`, archivos del starter, esqueletos de `processor.py` y `workflow.json`, `.gitignore`). Florencia lo revisó y confirmó que estaba completo. Se invitó a Florencia y a Romina como colaboradoras: Florencia aceptó el 4/12 y la invitación de Romina quedó pendiente. Evidencia: historial de commits y página de colaboradores del repositorio.
  - Bloque A (Florencia): creación de la rama de trabajo `florencia`; creación de `processor.py` con la estructura inicial de funciones; revisión de la especificación técnica para identificar las responsabilidades del módulo; primeros avances en la implementación de las funciones.
- **Decisiones y motivos:**
  - El control del repositorio lo hizo Florencia para que la revisión la hiciera una integrante distinta de quien subió los archivos, como en la revisión cruzada acordada.
  - Bloque A: se decidió trabajar en una rama independiente para desarrollar y probar los cambios antes de integrarlos a la rama principal mediante un pull request.
- **Dificultades y cómo se investigaron:**
  - Repositorio: [A completar]
  - Bloque A: fue necesario interpretar la estructura del proyecto y organizar las tareas de acuerdo con los requisitos de la especificación técnica. Se revisaron los archivos proporcionados como punto de partida.
- **Uso de IA o ayuda externa y cómo se verificó:**
  - Se siguieron los pasos que dio Claude para publicar el repositorio desde VS Code. Florencia verificó el resultado en GitHub.
  - Bloque A: se utilizó ChatGPT como apoyo para comprender los requisitos, organizar el desarrollo y resolver dudas sobre Python. Las sugerencias se analizaron y se probaron en el entorno de trabajo.
- **Material generado que se corrigió o descartó y motivo:** repositorio: ninguno. Bloque A: se trabajó sobre el esqueleto inicial de `processor.py`, ajustando su estructura según las responsabilidades identificadas.
- **Próximos pasos y responsables:** recordarle a Romina que acepte la invitación al repositorio (Deborah). Preparar el entorno (Tarea 1, las tres). Esperados previos de las 12 consultas (Deborah, bloque C). Continuar con la implementación y prueba de las funciones de `processor.py` (Florencia).

### 5 de diciembre de 2026 · Inicio del bloque C y funciones de configuración y estado del procesador

- **Fecha y participantes:** 05/12/2026. Deborah (bloque C) y Florencia (bloque A).
- **Propósito de la sesión:** comenzar el trabajo del bloque C · Pruebas y documentación. Avanzar en la implementación de las funciones de configuración y persistencia del estado de `processor.py` (bloque A).
- **Cambios realizados y evidencia asociada:**
  - Bloque C (Deborah): se abrió un espacio de trabajo con IA dedicado al bloque C, que funciona como guía de las tareas del rol y seguimiento de la ejecución de cada parte. Se revisaron los resultados esperados de las 12 consultas en `docs/pruebas.md` contra `knowledge/knowledge_base.md` y la especificación técnica. Se definieron tres casos propios con sus resultados esperados: `consulta_013` (becas para extranjeros residentes), `consulta_014` (convenios con empresas) y `consulta_015` (cupos reservados por inclusión), con sus archivos en `inbox/`. Se registró el entorno de pruebas: n8n 2.46.5, la versión que fija `compose.yaml`. Se agregaron los casos propios a la decisión 3 de `docs/diseno.md` y a `docs/ia_responsable.md`, donde además se sumó un riesgo nuevo (13): que el sistema responda "no" sobre becas o cupos por inclusión porque la base no los menciona.
  - Bloque A (Florencia): desarrollo de `load_config()` para cargar y validar el archivo de configuración, de `load_state()` para recuperar los resultados guardados previamente y de `save_state()` para guardar el estado actualizado en formato JSON. Pruebas para comprobar la carga de configuraciones, el manejo de archivos inexistentes y corruptos, y la escritura y actualización del archivo de estado.
- **Decisiones y motivos:**
  - Bloque C: llevar el bloque con una guía propia y un seguimiento por partes, para no perder de vista ninguno de sus entregables (esperados de las 12 consultas, casos propios, comprobaciones técnicas, comparación antes/después, `docs/pruebas.md` y `presentacion/README.md`). Los tres casos propios se eligieron para probar derivaciones que las 12 consultas públicas no cubren del todo: temas relacionados con el ingreso sobre los que la base no dice nada (013 y 015), donde el sistema no debe contestar "no hay", y un tema que la base reserva a gestión humana (014). La 013 lleva categoría `inscripciones` porque la beca es algo previo al curso, de la ventana de ingreso. Las pruebas se hacen con n8n 2.46.5 porque es la versión con la que se levanta y se corrige el proyecto.
  - Bloque A: se decidió utilizar el modo de escritura `"w"` para guardar el diccionario completo del estado, ya que el programa actualiza los resultados existentes y necesita conservarlos. También se estableció que un archivo de estado corrupto debe generar un error visible y no sobrescribirse automáticamente.
- **Dificultades y cómo se investigaron:**
  - Bloque C: distinguir cuándo una negación de la base permite responder y cuándo hay que derivar. Se resolvió con la política de la especificación técnica: una negación explícita sobre un tema dentro del alcance resuelve; "no hay información publicada" no confirma que algo no exista; y si una parte de la consulta no se puede responder, se deriva la consulta completa.
  - Bloque A: surgieron dudas sobre los modos de apertura de archivos (`"w"` y `"a"`), el manejo de excepciones y la lectura de archivos JSON. Se revisó el funcionamiento de estas herramientas y se realizaron pruebas individuales.
- **Uso de IA o ayuda externa y cómo se verificó:**
  - Bloque C: se usa Claude como guía del rol y para el seguimiento de cada parte. Lo que proponga se contrasta con `knowledge/knowledge_base.md`, la especificación técnica y la rúbrica. Se verificó cada resultado esperado contra la sección de la base que lo respalda y contra la política de estados.
  - Bloque A: se utilizó ChatGPT como apoyo didáctico para comprender las funciones y las decisiones de implementación. Las propuestas se verificaron mediante pruebas ejecutadas en Python.
- **Material generado que se corrigió o descartó y motivo:**
  - Bloque C: se descartó un caso propio propuesto por la IA (asesoramiento migratorio), porque no se relaciona con las condiciones de ingreso al curso; se reemplazó por la consulta sobre becas para extranjeros residentes. Se sumaron los casos de convenios con empresas y de cupos por inclusión.
  - Bloque A: se utilizaron archivos JSON temporales para probar la lectura y escritura del estado. Se eliminaron al finalizar las pruebas para no incorporarlos al repositorio.
- **Próximos pasos y responsables:**
  - Florencia continúa con la identificación de consultas pendientes y la validación de las respuestas recibidas desde n8n (bloque A).
  - Preguntas a discutir en equipo, que se registran en `docs/diseno.md` una vez decididas (las tres):
    - consulta_012 («¿Cuánto dura el curso?»): ¿se deriva por ambigua o se responde con las duraciones de los tres cursos? La política de la especificación indica derivar las consultas ambiguas.
    - consulta_007, 008, 009 y 010 tienen dos temas: ¿qué categoría principal lleva cada una y por qué? La especificación pide justificar la elección. La propuesta de la decisión 2 de `docs/diseno.md` (si se deriva, la categoría del tema que provoca la derivación) daría `calendario` en la 009, y `docs/pruebas.md` hoy dice `inscripciones`.
    - Casos propios consulta_013 (becas para residentes extranjeros), consulta_014 (convenios con empresas) y consulta_015 (cupos por inclusión): ¿se aprueban con los resultados esperados de `docs/pruebas.md`? En la 013, ¿se confirma la categoría `inscripciones`?

### 6 de diciembre de 2026 · Entorno (Tarea 1), casos propios, workflow inicial y revisiones cruzadas

- **Fecha y participantes:** 06/12/2026. Deborah, Florencia y Romina.
- **Propósito de la sesión:** preparar y verificar el entorno local según `guia_de_inicio.md` (Tarea 1); revisar en equipo los casos propios propuestos por el bloque C; construir, probar y publicar la primera versión del workflow (bloque B); completar `processor.py` (bloque A); y hacer las revisiones cruzadas del procesador (bloque A) y de los casos propios (bloque C).
- **Cambios realizados y evidencia asociada:**
  - **Entorno (Tarea 1).**
    - Entorno de Deborah, verificado en Windows (terminal de VS Code): Docker 29.8.1 con Docker Desktop en ejecución, Docker Compose v5.5.1 (la consigna pide v2 o más) y Python 3.15.2 (pide 3.11 o más).
    - Desde la carpeta del repositorio, `docker compose up -d --wait` descargó la imagen de n8n 2.46.5 (unos 109 s), creó la red `entrega_default` y el volumen `entrega_n8n_data`, y el contenedor `entrega-n8n-1` quedó en estado healthy. `docker compose ps` mostró el servicio `Up (healthy)` en `127.0.0.1:5678`.
    - `ls -l /files/knowledge/knowledge_base.md` dentro del contenedor encontró la base de conocimiento (3020 bytes). Prueba adicional: `touch /files/knowledge/prueba.txt` falló con "Read-only file system", lo que confirma que la base está montada en solo lectura, como indica `compose.yaml`.
    - Se creó la cuenta local (owner) de n8n en `localhost:5678` y la credencial "Google Gemini(PaLM) Api account" con una clave individual de Google AI Studio. La clave queda guardada solo dentro de n8n: no está en el código, en el repositorio ni en capturas. La prueba de conexión dio "Connection tested successfully".
    - Romina abrió el repositorio desde Visual Studio Code, revisó `compose.yaml`, descargó e inició n8n con `docker compose up -d` (se crearon el contenedor, la red y el volumen) y accedió a n8n desde `http://localhost:5678`.
    - Florencia y Romina también levantaron su entorno local. Las tres verificaron que su n8n corre la versión fijada en `compose.yaml` (imagen `docker.n8n.io/n8nio/n8n:2.46.5`), con `docker compose exec n8n n8n --version` y desde n8n en Help → About n8n. Con esto la Tarea 1 queda completa para las tres.
  - **Casos de prueba (bloque C).**
    - Revisión cruzada de Romina (bloque B revisa a C): leyó `docs/pruebas.md`, comprobó la existencia de los 15 archivos de consultas en `inbox/`, revisó los casos propios sobre becas para extranjeros residentes, convenios empresariales y cupos reservados por inclusión, y comparó sus resultados esperados con la política de estados de la especificación técnica. Identificó que faltaba un caso que evaluara específicamente la categoría `fuera_de_alcance` y propuso una cuarta consulta propia sobre la validación de un título. También identificó la coincidencia entre el error observado durante las pruebas del workflow y el comportamiento esperado de la `consulta_011`.
    - Se aprobaron los casos propios `consulta_013` (becas para extranjeros residentes), `consulta_014` (convenios con empresas) y `consulta_015` (cupos reservados por inclusión) con los resultados esperados de `docs/pruebas.md`, y la categoría `inscripciones` de la 013.
    - Se agregó un cuarto caso propio, `consulta_016`: «Soy extranjero, ¿cómo puedo validar mi título?». Resultado esperado: `needs_review`, categoría `fuera_de_alcance`. Se creó `inbox/consulta_016.txt` y se agregó su resultado esperado en `docs/pruebas.md`.
    - Se confirmaron los resultados esperados de las consultas 007 a 010 y 012 tal como están en `docs/pruebas.md`.
    - Se actualizó `docs/diseno.md`: decisión 2 (categoría principal en consultas con varios temas) y decisión 3 (caso fuera de alcance `consulta_016`).
  - **Workflow (bloque B, Romina).**
    - Construcción del workflow en n8n: nodo Webhook con método POST, ruta `consultas` y respuesta mediante Respond to Webhook; nodo Read/Write Files from Disk para leer `knowledge_base.md` desde `/files/knowledge/knowledge_base.md`; nodo Extract from File para convertir el contenido del archivo en texto y guardarlo en el campo `knowledge_base`.
    - Conexión con Gemini: nodo Google Gemini con la operación Message a Model, API Key generada en Google AI Studio y configurada como credencial en n8n, modelo gemini-3.5-flash-lite. Se leyeron `especificacion_tecnica.md` y `README.md` para elaborar el prompt inicial, que usa expresiones dinámicas para incorporar la base de conocimiento, el identificador y la pregunta recibida. Se activaron las opciones Simplify Output y Output Content as JSON.
    - Pruebas: se configuró Respond to Webhook para devolver JSON y se enviaron consultas de prueba con `curl` desde la terminal de VS Code. Se corrigió la ruta de acceso a la base de conocimiento y se adaptó la respuesta de Gemini con la expresión `{{ JSON.parse($json.content.parts[0].text) }}` para devolver directamente los seis campos del contrato.
    - prueba_001 (contacto con el área administrativa): HTTP 200, estado `resolved`, categoría `institucion` y una respuesta acorde con el ejemplo de la especificación técnica.
    - prueba_002 (disponibilidad de cursos presenciales en enero de 2027): HTTP 200 y JSON válido, pero Gemini asignó `resolved` cuando correspondía `needs_review`.
    - Publicación: se revisaron `criterios_evaluacion.md` y `knowledge/knowledge_base.md`, se nombró el workflow «Centro Horizonte - Gestión de consultas» y se publicó la versión «v1 - Linea de base». Se comprobó la URL de producción `http://127.0.0.1:5678/webhook/consultas` con una solicitud POST con `curl`.
    - prueba_003 (costo de Programación Inicial): HTTP 200, categoría `cursos`, estado `resolved`, respuesta correcta, motivo `null` y fuente `cursos`.
  - **Procesador (bloque A, Florencia).**
    - Desarrollo de `list_pending()` para identificar consultas nuevas y consultas que deben reintentarse por tener estado `error`; de `validate_response()` para verificar que las respuestas de n8n cumplan el contrato; de `process_query()` para enviar las consultas al webhook, validar las respuestas y registrar errores técnicos o de validación; y de `main()` para coordinar la carga de configuración, la recuperación del estado, el procesamiento de consultas y el guardado de resultados.
    - Preparación y envío de los cambios a GitHub mediante un pull request desde la rama `florencia` hacia `main`.
    - Revisión cruzada de Deborah (bloque C revisa a A): revisó `processor.py` de la rama `florencia` (5 commits) contra la especificación técnica y le pasó las observaciones a Florencia. Error que impide ejecutarlo: falta `from pathlib import Path`. Ajustes: mover o borrar la línea `#!/usr/bin/env python3`, procesar `consulta_*.txt` en orden con `sorted`, quitar el salto de línea final de la pregunta y sacar comentarios internos. Mejora opcional: guardar el estado en un archivo temporal y reemplazarlo con `os.replace`. Cumple: solo biblioteca estándar, no reenvía consultas finalizadas, reintenta las `error` una vez por ejecución, no sobrescribe un estado corrupto, valida los seis campos del contrato y guarda el estado después de cada consulta.
    - Revisión cruzada de Florencia (bloque A revisa a B): revisó el pull request de Romina, verificó los cambios y los consideró correctos. Respondió el pull request y quedó pendiente que Romina integre sus cambios.
  - **Repositorio.** Romina (`romicastro46`) aceptó la invitación al repositorio de GitHub. Las tres integrantes figuran como colaboradoras, junto con Florencia (`florenciacarrion-art`).
- **Decisiones y motivos:**
  - No se renombra ni se mueve la carpeta del repositorio, porque el nombre del volumen de n8n (`entrega_n8n_data`) sale del nombre de la carpeta. Si cambiara, n8n arrancaría con un volumen nuevo y vacío.
  - Se omitió la "licencia gratuita" que n8n ofrece al crear la cuenta: sus funciones (depuración avanzada, búsqueda de ejecuciones, carpetas) no hacen falta para la consigna, así las tres trabajan con el mismo n8n, y se evita enviar un correo a un tercero sin necesidad (minimización de datos).
  - No se actualiza n8n, aunque la interfaz muestra el aviso "Update (5 versions behind)". La consigna pide la versión 2.46.5 y, con la versión fija, las tres tienen el mismo entorno y los resultados son reproducibles, compatibles con el entorno de evaluación; en el curso ya hubo problemas por diferencias de versión (2.49.7). Además, con Docker la versión no cambia desde la interfaz de n8n: solo cambia si se edita la etiqueta de la imagen en `compose.yaml` y se vuelve a levantar el contenedor, así que no se puede actualizar por accidente.
  - Se sumó un caso fuera de alcance porque ninguno de los casos propios probaba esa categoría. El objetivo es comprobar que Gemini pueda diferenciar entre la falta de información sobre un tema institucional y una consulta ajena al Centro Horizonte. La validación de títulos es un trámite que no gestiona el Centro Horizonte y la base de conocimiento no lo menciona; además, la base aclara que la constancia del curso no equivale a un título universitario. El sistema tiene que derivarla sin inventar un procedimiento.
  - La `consulta_012` se deriva (`needs_review`) porque no dice de qué curso se trata y hay tres con duraciones distintas; la política de la especificación indica derivar las consultas ambiguas.
  - En las consultas con varios temas, la categoría principal es la del tema de la primera pregunta y la respuesta atiende todas las partes: `inscripciones` para la 007, 009 y 010, y `cursos` para la 008.
  - Bloque B: utilizar nodos específicos para la lectura y extracción del archivo, manteniendo la base de conocimiento separada del prompt. De esta manera, el workflow consulta el contenido actualizado del archivo sin modificar manualmente las instrucciones de Gemini.
  - Bloque B: el prompt usa exclusivamente la información de la base de conocimiento, respeta las categorías y los estados de la especificación técnica y pide una respuesta JSON con los seis campos del contrato. Se incorporó una instrucción para evitar que las consultas puedan modificar las reglas del prompt. La API Key se guardó únicamente en las credenciales de n8n.
  - Bloque B: separar la comprobación técnica del workflow de la evaluación de la calidad de las respuestas, y conservar el prompt inicial sin modificaciones, publicado como «v1 - Linea de base», para comparar los resultados antes y después de implementar la mejora.
  - Bloque A: separar las responsabilidades entre las funciones para facilitar su comprensión, prueba y mantenimiento. Las consultas con estado `resolved` o `needs_review` no se procesan nuevamente; las que tienen estado `error` pueden reintentarse.
  - Las revisiones cruzadas se hacen antes de integrar a la rama principal, para verificar los aportes individuales.
- **Dificultades y cómo se investigaron:**
  - Al revisar la rama de Florencia, `git diff main origin/florencia` mostraba como borrados la bitácora, el diseño y las consultas 013 a 016. Se investigó con `git log` y se vio que la rama había salido del primer commit (4/12) y no estaba actualizada con `main`: no había nada borrado. Para ver solo sus cambios se usó `git diff main...origin/florencia` (tres puntos), que mostró únicamente `processor.py`.
  - Entorno de Romina: se intentó conectar un proveedor de inteligencia artificial desde el asistente de n8n, lo que generó errores de conexión. Se identificó que esta configuración no era necesaria para construir el workflow solicitado.
  - Bloque B: hubo que distinguir entre la ubicación del archivo dentro del repositorio y su ubicación dentro del contenedor de Docker. Se revisó `compose.yaml` y se comprobó la existencia del archivo con `find . -name "knowledge_base.md"`.
  - Bloque B: la conexión con Gemini devolvía el error Bad Request. Una consulta directa a la API de Google con `curl` desde VS Code devolvió `API_KEY_INVALID`; se generó una clave válida en Google AI Studio y n8n confirmó la conexión.
  - Bloque B: la primera solicitud devolvió HTTP 200 pero sin contenido; se revisó el historial de ejecuciones de n8n y se probó el workflow completo. Después se obtuvo un HTTP 500 con el mensaje "No file(s) found": se corrigió la ruta y se verificó el acceso al archivo con `docker compose exec n8n ls -l /files/knowledge/knowledge_base.md`. Gemini devolvía información adicional que no formaba parte del contrato JSON: se corrigió extrayendo y convirtiendo el contenido de su respuesta. Se detectó una clasificación incorrecta ante una consulta sobre disponibilidad futura de cursos, una posible oportunidad de mejora del prompt. En la publicación y la prueba de producción no hubo nuevos errores.
  - Revisión del bloque C: dos de las tres consultas adicionales evalúan situaciones similares de ausencia de información. Se revisaron las categorías permitidas en `especificacion_tecnica.md` para identificar escenarios que todavía no estaban contemplados.
  - Bloque A: se trabajó sobre la lógica de validación del contrato, el manejo de errores y la integración entre las funciones. Se revisó `http_client.py` para comprender qué errores ya gestiona el transporte HTTP y no duplicar responsabilidades. Las observaciones de la revisión del pull request permitieron identificar ajustes pendientes.
- **Uso de IA o ayuda externa y cómo se verificó:**
  - Claude guió los comandos del entorno de Deborah paso a paso. Cada resultado se verificó con la salida real de la terminal (versiones, estado del contenedor y presencia de la base).
  - Claude ayudó en la revisión de `processor.py`: Deborah pegó el código y Claude lo contrastó con `especificacion_tecnica.md` y `http_client.py`. Deborah revisó la lista de observaciones antes de pasársela a Florencia.
  - Se usaron Claude y ChatGPT para dar formato al resultado esperado de los casos propios (estado, categoría, fuentes y motivo según el contrato de la especificación técnica). El equipo definió el contenido (qué preguntar y si corresponde responder o derivar) y verificó el formato contra `especificacion_tecnica.md` y `knowledge/knowledge_base.md`.
  - Romina usó ChatGPT para interpretar los comandos de Docker, comprender el entorno de n8n y orientar la configuración inicial (verificado con la salida de la terminal y el acceso a n8n desde el navegador); como guía para seleccionar y configurar los nodos (contrastado con `compose.yaml`, la estructura del repositorio y la especificación técnica); para orientar la configuración de Gemini, investigar el error de conexión y elaborar el borrador del prompt (contrastado con la especificación técnica y el README, y verificado con la validación de la credencial en n8n); para interpretar los errores de las pruebas y proponer correcciones (cada sugerencia se comprobó con nuevas ejecuciones y se contrastó con la especificación y los esperados de `docs/pruebas.md`); para publicar el workflow (verificado con una solicitud real desde VS Code contra la base y el contrato JSON); y para analizar los casos propios del bloque C (se revisó que las sugerencias correspondieran a los requisitos del proyecto).
  - Florencia usó ChatGPT para revisar la lógica de `processor.py`, resolver dudas de implementación y preparar pruebas. Contrastó las sugerencias con la especificación técnica y el código existente. También recibió retroalimentación de las compañeras en la revisión de pull requests.
- **Material generado que se corrigió o descartó y motivo:**
  - Se descartó la configuración del asistente de IA integrado en n8n, porque la conexión con Gemini se hace directamente desde un nodo del workflow.
  - Se usó la ruta interna del contenedor de Docker en lugar de la ruta relativa del repositorio, para que n8n acceda a la base de conocimiento.
  - Se descartó la credencial inicial de Gemini por no ser una clave válida de Google. El prompt se adaptó a los requisitos del proyecto, evitando instrucciones genéricas que no respetaran el contrato JSON.
  - Se reemplazó la expresión inicial `{{ $json }}` del nodo Respond to Webhook porque devolvía información adicional de Gemini. Se mantuvo el prompt inicial para no alterar la línea de base.
  - Revisión del bloque C: no se modificaron las consultas existentes ni los archivos del bloque C; la cuarta consulta quedó como propuesta para discutir en equipo.
  - Bloque A: se descartaron los archivos temporales usados en las pruebas. Las observaciones de la revisión se incorporan en la corrección del 7/12.
- **Próximos pasos y responsables:**
  - Florencia y Romina agregan sus versiones y los problemas que hayan tenido al levantar el entorno [A completar: Florencia y Romina].
  - Florencia corrige `processor.py` según la revisión de Deborah, actualiza su rama con `main` y actualiza el pull request (bloque A). Deborah continúa la revisión una vez actualizados los cambios.
  - Romina exporta `workflow.json`, comprueba que no contenga claves, lo comparte con el equipo e integra los cambios de su rama luego de la revisión (bloque B, para el 8/12).
  - Pruebas completas de la línea de base y definición de la mejora del workflow (las tres).

### 7 de diciembre de 2026 · Pull requests, correcciones del procesador y exportación del workflow

- **Fecha y participantes:** 07/12/2026. Deborah, Florencia y Romina.
- **Propósito de la sesión:** seguir la integración de los bloques en `main` mediante pull requests y revisión cruzada; corregir `processor.py` según la revisión (bloque A); exportar el workflow de la línea de base y documentarlo (bloque B).
- **Cambios realizados y evidencia asociada:**
  - Romina abrió el pull request #2, «Documentar desarrollo y pruebas iniciales del bloque B», desde la rama `romina-b-workflow` hacia `main` (2 commits).
  - Florencia revisó el pull request #2 según la revisión cruzada acordada y comentó que lo agregado a la bitácora incorpora información nueva sin eliminar ni modificar el contenido previo: «Todo ok!».
  - Al momento de esa revisión, el pull request #2 solo modificaba `docs/bitacora.md` y todavía no incluía `workflow.json` (bloque B).
  - GitHub marcó un conflicto en `docs/bitacora.md` que impedía mezclar el pull request #2. Evidencia: página del pull request #2.
  - Romina actualizó la rama `romina-b-workflow` con los cambios de `main` y resolvió los conflictos de la integración. Exportó `workflow.json` de la versión v1 (línea de base) y revisó el archivo exportado para que no expusiera claves de API. Actualizó la sección 7 de `docs/diseno.md` con los cinco nodos del workflow, la configuración de Gemini y las reglas del prompt inicial.
  - Deborah revisó el pull request #1 de Florencia, «Desarrollo del archivo processor.py» (rama `florencia` → `main`, 5 commits, un solo archivo cambiado: `processor.py`). Al momento de la revisión todavía no incluía las correcciones del 6/12: faltaba `from pathlib import Path`, la línea `#!/usr/bin/env python3` seguía en la línea 14, `inbox.glob("*.txt")` no filtraba por `consulta_*.txt` ni ordenaba con `sorted`, y la pregunta se leía sin quitar el salto de línea final. No se aprueba hasta que estén las correcciones. Evidencia: pestaña «Files changed» del pull request #1.
  - Florencia corrigió `processor.py`: agregó la importación de `Path` al inicio; modificó `list_pending()` para usar `sorted(inbox.glob("consulta_*.txt"))`, de modo que las consultas se procesen en un orden predecible y solo se tomen los archivos correspondientes; y cambió la lectura de cada consulta a `question = file.read().strip()`, para quitar espacios y saltos de línea al inicio o al final antes de enviarla al webhook. También actualizó la bitácora con las actividades de sus jornadas y las revisiones cruzadas.
  - Se actualizó `README.md` y se subió a `main` solo ese archivo. Evidencia: historial de commits del repositorio.
- **Decisiones y motivos:**
  - Del README se sube solo `README.md`, sin tocar la bitácora, para no sumar cambios al archivo que tenía el conflicto del pull request #2.
  - El conflicto lo resuelve quien abrió el pull request (Romina), porque es quien sabe qué agregó. Se conservan las dos versiones (las entradas de `main` y la suya), en orden de fecha, sin borrar texto de ninguna.
  - Los cambios nuevos en la bitácora desde `main` se suben después de mezclar el pull request #2, para no generar otro conflicto en el mismo archivo.
  - Bloque B: se conserva el prompt inicial para contar con una línea de base que permita comparar los resultados con la versión mejorada.
  - Bloque A: se ordenan alfabéticamente los archivos de entrada para mantener un procesamiento consistente, y se usa `.strip()` para no enviar saltos de línea innecesarios al webhook.
- **Dificultades y cómo se investigaron:**
  - Las entradas que Romina agregó a la bitácora no aparecían en las copias locales aunque se hacía `git pull` antes de editar. Se investigó y se vio que `git pull` trae solo lo que está en `main`, y los cambios de Romina están en su rama hasta que se mezcle el pull request. Mientras tanto, en `main` se sumaron las entradas del 5 y 6/12 en la misma parte del archivo, y por eso GitHub no puede juntar las dos versiones automáticamente. Para ver los cambios de la rama sin modificar nada se usa la pestaña «Files changed» del pull request.
  - Bloque B: hubo conflictos al integrar las ramas de Git. Se revisaron los archivos y las diferencias entre versiones para preservar los aportes de todas las integrantes.
  - Bloque A: las observaciones de la revisión permitieron detectar detalles que faltaban en la implementación, como la importación de `Path` y la normalización del texto leído desde los archivos. Se revisó el código y se hicieron los ajustes.
- **Uso de IA o ayuda externa y cómo se verificó:**
  - Claude explicó por qué los cambios de una rama no llegan con `git pull` y cómo se origina el conflicto. Se verificó en GitHub, en la página del pull request #2. Claude también explicó el código de `processor.py` función por función, para que todas puedan explicarlo en la defensa; la explicación se contrastó con el código de la rama `florencia` y con la especificación técnica.
  - Romina usó ChatGPT para interpretar los comandos de Git, resolver conflictos y organizar la documentación técnica. Los resultados se verificaron en la terminal y revisando los archivos modificados.
  - Florencia usó ChatGPT para comprender las observaciones recibidas, hacer las correcciones y redactar la documentación. Los cambios se contrastaron con los comentarios del pull request y los requisitos del proyecto.
- **Material generado que se corrigió o descartó y motivo:** se corrigieron los conflictos de integración y se documentaron las decisiones técnicas del workflow (Romina). Se corrigió `processor.py` a partir de las observaciones de la revisión y se actualizó la bitácora (Florencia).
- **Próximos pasos y responsables:**
  - Romina sube los cambios pendientes (incluido `workflow.json`), verifica el pull request #2 y se mezcla; coordina la integración con Florencia y las pruebas con Deborah; implementa la mejora del prompt y documenta la comparación entre ambas versiones (bloque B).
  - Florencia actualiza el pull request #1 con las correcciones y lo deja disponible para una nueva revisión de Deborah. Completa su parte de `docs/diseno.md` y escribe los comandos de ejecución en el README (bloque A).
  - Deborah revisa el pull request #1 actualizado (revisión cruzada del bloque A).

### 8 de diciembre de 2026 · Integración de los bloques A y B en main y primeras pruebas del sistema completo

- **Fecha y participantes:** 08/12/2026. Deborah, Florencia y Romina.
- **Propósito de la sesión:** integrar en `main` el procesador (bloque A) y el workflow (bloque B), probar el sistema completo y ordenar la bitácora.
- **Cambios realizados y evidencia asociada:**
  - Florencia subió al pull request #1 las correcciones de la revisión: `from pathlib import Path`, la línea `#!/usr/bin/env python3` al inicio del archivo, `sorted(inbox.glob("consulta_*.txt"))` y `.strip()` al leer cada consulta. Deborah lo aprobó y lo mezcló en `main`. Evidencia: pull request #1.
  - Romina resolvió el conflicto de `docs/bitacora.md` (commit «Integra cambios de main y resuelve conflictos de bitácora»). Florencia revisó y aprobó el pull request #2, y Romina lo mezcló en `main` con `workflow.json`. Evidencia: pull request #2.
  - Prueba del procesador en `main`, sin el workflow: arrancó sin estado, creó `data/state.json` y procesó las 16 consultas en orden (001 a 016). Todas quedaron en `error` con su `id` y su motivo, sin que el programa se detuviera. Con n8n apagado, el motivo fue `WinError 10061` (conexión rechazada). Evidencia: salida de la terminal y `data/state.json`.
  - Se importó `workflow.json` en el n8n local de Deborah, se eligió su credencial de Gemini (la credencial no viaja en el archivo) y se publicó el workflow. Al correr `python processor.py`, las consultas llegaron a n8n y se leyó la base de conocimiento, pero Gemini respondió «Service unavailable» (503). n8n devolvió HTTP 500 y el procesador registró cada consulta como `error` con el motivo «El Webhook devolvió HTTP 500». Evidencia: pestaña Executions de n8n y `data/state.json`.
  - Línea de base, 19:25: con Gemini ya respondiendo, primera ejecución completa del inbox (16 consultas) con la primera versión del workflow. 13 de 16 consultas coincidieron en estado con lo esperado. La 009 y la 011 quedaron en `resolved` cuando se esperaba `needs_review`: el sistema trata la falta de información como una respuesta negativa. La 005 quedó en `error` (HTTP 500 del webhook). Las categorías difieren de lo esperado en la 002, la 007 y la 013 sin afectar el estado. Se guardó una copia del estado en `data/state_linea_base_2026-12-08.json`, que no se sube al repositorio. Evidencia: `docs/pruebas.md`.
  - Prueba de persistencia sobre el estado real de la línea de base: la segunda ejecución reenvió solo la 005, que pasó a `resolved` con la categoría esperada (ejecución 33 de n8n, 19:59). `Compare-Object` entre la copia de la línea de base y `data/state.json` mostró cambios únicamente en la 005, y en n8n apareció una sola ejecución nueva. La tercera ejecución, con las 16 consultas finalizadas, mostró «No hay consultas pendientes.». Resultado final: 14 de 16 coinciden en estado. Evidencia: `docs/pruebas.md`, salida de la terminal y pestaña Executions de n8n.
  - Se armaron los pasos de las comprobaciones técnicas (los resultados esperados van en `docs/pruebas.md`).
  - Se corrigió el diagrama de `docs/diseno.md` para que GitHub lo dibuje. Se verificó en GitHub que se ve bien.
  - Se reordenó `docs/bitacora.md` por día: cada fecha tiene una sola entrada con los aportes de las tres integrantes, con el mismo formato, sin quitar contenido. Se agregaron al resumen del uso de IA las filas que faltaban.
- **Decisiones y motivos:**
  - Desde ahora, cada pull request de código se prueba en una computadora del equipo antes de mezclarlo. El pull request #1 se mezcló sin probarlo antes; se probó después en `main`, y si hubiera fallado se corregía con un pull request nuevo o con `git revert`, sin reescribir el historial.
  - Ante el error 503 no se cambia de modelo, porque la consigna fija gemini-3.5-flash-lite. Se vuelve a correr el procesador más tarde sin borrar `data/state.json`: las consultas en `error` se reintentan solas, y eso prueba también el reintento.
  - La línea de base se registra con el prompt inicial sin cambios, para compararla con la versión mejorada. La 009 y la 011 quedan como candidatas para la mejora (Tarea 5), porque muestran el riesgo de tomar la falta de información como un «no».
  - Se propone a Romina activar Retry On Fail en el nodo de Gemini (2 intentos, unos 5 segundos de espera) para que n8n reintente antes de devolver el error. Lo decide y lo sube ella, porque es un cambio del workflow.
- **Dificultades y cómo se investigaron:** el error 503 hizo pensar en un problema de la clave de Gemini. Se descartó porque una clave inválida devuelve 400 o 403 y una cuota agotada devuelve 429; el 503 indica que el servidor de Google estaba saturado. En la pestaña Executions se vio que la consulta llegaba y se cortaba recién en el nodo de Gemini. En el foro oficial de Google hay reportes de 503 repetidos con este mismo modelo en la capa gratuita. El fallo fue pasajero: en la ejecución de las 19:25 Gemini respondió, y el HTTP 500 de la 005 se resolvió solo al reintentar.
- **Uso de IA o ayuda externa y cómo se verificó:** Claude guió las pruebas del procesador, la importación del workflow y la lectura de los errores. Cada paso se verificó con la salida de la terminal, `data/state.json` y la pestaña Executions de n8n, y la causa del 503 se contrastó con el foro oficial de Google. Claude reordenó la bitácora por día; Deborah la revisó y corrigió un dato antes de subirla. Florencia y Romina: [A completar: uso de IA en sus tareas del día].
- **Material generado que se corrigió o descartó y motivo:** en la bitácora reordenada se corrigió que el caso fuera de alcance propuesto por Romina es el de validación de títulos.
- **Próximos pasos y responsables:** completar las demás comprobaciones técnicas en `docs/pruebas.md` (Deborah). Decidir si se acepta la categoría de la 013 o se ajusta el prompt [A decidir] (las tres). Actualizar con estos resultados el README (ejemplo de respuesta real y salida del programa), `docs/ia_responsable.md` (riesgo 2 con la 009 y la 011, y riesgo de Gemini con el 503 y la recuperación de la 005) y `docs/diseno.md` (decisión 6, reintento de la 005) (Deborah). Decidir si se activa Retry On Fail en el nodo de Gemini (Romina). Definir la mejora del workflow a partir de la 009 y la 011 (las tres).

### 9 de diciembre de 2026 · Análisis de la línea de base, reparto de la Tarea 5 y comprobaciones técnicas

- **Fecha y participantes:** 09/12/2026. Deborah, Florencia y Romina.
- **Propósito de la sesión:** analizar los desvíos de la línea de base para decidir la mejora (Tarea 5), repartir las tareas pendientes y hacer las comprobaciones técnicas del procesador.
- **Cambios realizados y evidencia asociada:**
  - Se ordenaron los desvíos de la línea de base del más alejado al menos alejado, con una solución posible para cada uno. Lo principal: la 009 y la 011 respondieron cuando debían derivar, porque tratan la falta de información como una respuesta. Las dos se corrigen con un mismo cambio: reescribir la regla 5 del prompt para separar una negación explícita de una ausencia de información. Le siguen el motivo de la 013 y la 016, y las categorías de la 007 y la 002. Se compartió con el equipo un cuadro con lo esperado, lo que respondió el sistema y la decisión a tomar en cada caso. Evidencia: `Pruebas/Desvios linea de base - esperado vs respondido.png`.
  - Se revisaron en n8n las 14 reglas del prompt del nodo «Message a model» y se confirmó que coinciden con el `workflow.json` del repositorio.
  - Reparto de la Tarea 5, enviado al equipo por Discord: las tres deciden en reunión el cambio de la regla 5; Romina lo aplica en el workflow y sube `workflow.json` por pull request; después las tres repiten las 16 consultas con el estado vacío y comparan con la línea de base (14 de 16). Comprobaciones técnicas: Florencia, consulta vacía y estado corrupto; Romina, JSON inválido o fuera de contrato; Deborah, n8n apagado y recuperación. Decisiones abiertas: Retry On Fail en el nodo de Gemini (Romina) y la categoría de la 013 (las tres).
  - Mejora del prompt (Romina): reforzó la regla 5 del prompt. Probadas una por una, la 009 y la 011 ahora devuelven `needs_review`, como se esperaba. Publicó en su n8n la versión «v2 - Mejora de la política de derivación» del workflow. Al intentar la ejecución completa de las 16 consultas desde la URL de producción volvió a aparecer el HTTP 500: en la pestaña Executions se vio que el fallo está en el nodo «Message a model», con el mensaje «Service unavailable - try again later or consider setting this node to retry automatically» (ejecución del 9/12, 14:18). La mejora queda validada en las dos consultas; falta la ejecución completa de las 16. Evidencia: captura de Executions de n8n.
  - Comprobación «n8n apagado» (Deborah), con una copia de prueba (`data/prueba/`, consultas 004 y 006): con `docker compose stop n8n`, el procesador no se cayó y dejó las dos en `error` con el motivo «No se pudo leer la respuesta del Webhook: … WinError 10061 …». Al levantar n8n con `docker compose start n8n`, las siguientes ejecuciones las resolvieron reintentando solo las pendientes, y la última mostró «No hay consultas pendientes.». Cumple. Evidencia: `docs/pruebas.md` y salida de la terminal.
  - Comprobación «consulta vacía» (hecha por Deborah): con un `consulta_vacia.txt` de 0 bytes, Python la registró como `error` con el motivo «La consulta está vacía o no es un texto válido.», sin enviarla a n8n, y la 004 y la 006 conservaron su resultado. Cumple. Evidencia: `docs/pruebas.md`.
  - Comprobación «estado corrupto» (hecha por Deborah): con `data/prueba/state.json` reemplazado por `{ esto no es JSON`, el procesador mostró «Error: el archivo de estado está corrupto.» y no procesó ninguna consulta. `Get-FileHash` dio la misma huella antes y después, así que el archivo no se sobrescribió. Cumple. Evidencia: `docs/pruebas.md`.
  - Se armó con Gemini una infografía del funcionamiento de `processor.py` para la defensa y se revisó contra el código de `main`: se corrigieron las «correcciones pendientes» (ya aplicadas), el patrón `inbox/consulta_*.txt` y la ubicación de `.strip()`, y se quitó un texto del prompt que Gemini copió como subtítulo.
- **Decisiones y motivos:**
  - La mejora que se mide antes y después es el cambio de la regla 5, porque corrige los dos desvíos de estado (009 y 011) con un solo cambio. Los ajustes de categoría quedan para después, para no mezclar efectos en la comparación.
  - La versión mejorada se publica con otro nombre («v2») para distinguirla de la línea de base («v1») y poder comparar las dos.
  - Las comprobaciones técnicas se hacen sobre una copia de prueba (`data/prueba/` y un `config.json` con esas rutas), para no tocar el estado real de la línea de base.
  - La comprobación de n8n apagado no depende del cambio del prompt, porque mide cómo reacciona Python cuando n8n no responde, no lo que contesta Gemini. Sirve además como fallo técnico recuperado para la demostración.
  - `docs/pruebas.md` se sube sin esperar el pull request de Romina, porque ella cambia `workflow.json` y no los docs, así que no hay conflicto.
- **Dificultades y cómo se investigaron:** la ejecución completa con la versión v2 volvió a fallar por indisponibilidad de Gemini (HTTP 500 en n8n por el «Service unavailable» del nodo de Gemini), el mismo fallo pasajero del 8/12. Romina lo confirmó en las ejecuciones de n8n y va a evaluar los reintentos automáticos del nodo. Al preparar la prueba de n8n apagado, se editó `config.json` antes de hacer la copia de respaldo. Se restauró a mano con los valores originales, que estaban en una captura anterior. En la primera ejecución con n8n otra vez prendido, la 004 se resolvió y la 006 todavía falló mientras n8n terminaba de arrancar; la siguiente ejecución reintentó solo la 006 y la resolvió.
- **Uso de IA o ayuda externa y cómo se verificó:** Claude propuso el orden de prioridad de los desvíos y el texto de la nueva regla 5, que se contrastaron con el prompt real de `workflow.json` y con `docs/pruebas.md`. Claude guió las comprobaciones técnicas, y cada resultado se verificó con la salida de la terminal, el contenido de `state.json` y `Get-FileHash`. Gemini generó la infografía de `processor.py`, que se revisó contra el código de `main`. Romina utilizó ChatGPT para reforzar el prompt, interpretar errores y orientar la exportación del workflow. Verificó los resultados mediante las respuestas del webhook, Executions y git diff. Florencia: [A completar].
- **Material generado que se corrigió o descartó y motivo:** en la infografía de Gemini se corrigieron cuatro errores para que coincida con el código actual (ver arriba).
- **Próximos pasos y responsables:** Romina evalúa los reintentos automáticos (Retry On Fail) en el nodo de Gemini, sube `workflow.json` v2 por pull request y hace la comprobación de JSON inválido o fuera de contrato. Decidir la categoría de la 013 (las tres). Deborah prueba el pull request antes de mezclarlo. Repetir las 16 consultas con la versión v2 y el estado vacío cuando Gemini responda y completar en `docs/pruebas.md` la comparación de la mejora y las limitaciones (las tres; Deborah registra).

### 10 de diciembre de 2026 · Ejecución completa de la v2, comprobaciones finales y README

- **Fecha y participantes:** 10/12/2026. Deborah, Florencia y Romina.
- **Propósito de la sesión:** repetir las 16 consultas con el workflow v2 (regla 5 reforzada) y compararlas con la línea de base del 8/12 y con los resultados esperados (Tarea 5). Completar las comprobaciones técnicas pendientes (JSON inválido o fuera de contrato y consulta con identificador nuevo) y mejorar las instrucciones del README.
- **Cambios realizados y evidencia asociada:**
  - Ejecución completa con la v2 (Romina): las 16 consultas con un archivo de estado nuevo, sin fallos técnicos. Resultado: 9 `resolved`, 7 `needs_review` y ningún `error`. Evidencia: `state_v2_2026-12-10.json` (local, no va al repositorio) y el PDF «Resultados de ejecución · Workflow v2» que armó Romina.
  - Comparación con los esperados y la línea de base (Deborah): 15 de 16 coinciden en estado, contra 14 de 16 en la línea de base. La 009 y la 011 pasan a `needs_review`, que era el objetivo de la mejora. La 005 salió `resolved` en la primera ejecución. La 001 dejó de citar `inscripciones` de más y la 007 ahora aclara que tampoco se piden conocimientos de programación. Evidencia: `docs/pruebas.md`, sección «Comparación de una mejora».
  - Regresión en la 014 («¿Existen convenios con empresas?»): pasó de `needs_review` a `resolved` con la respuesta «Las preguntas sobre convenios empresariales o contrataciones especiales se resuelven manualmente». Correspondía derivarla, porque la base reserva el tema a una persona.
  - Categorías: las que difieren de lo esperado pasan de 3 (002, 007 y 013) a 5. Se suman la 009 (`calendario` en vez de `inscripciones`) y la 016 (`institucion`, cuando en la línea de base había dado `fuera_de_alcance`). La 013 cambió de `fuera_de_alcance` a `institucion` y sigue sin coincidir. Ninguna cambia el estado.
  - Comprobación de JSON inválido o fuera de contrato (Romina): con un workflow de prueba aparte en n8n (nodos Webhook y Respond to Webhook) y la copia `data/prueba/`, sin tocar el workflow principal ni `processor.py`. Una respuesta en texto que no es JSON quedó en `error` con el motivo «El Webhook devolvió JSON inválido», y un JSON sin el campo `sources` quedó en `error` con «Falta un campo obligatorio: sources». Una solicitud con JSON inválido enviada al Webhook recibió HTTP 422 de n8n. Evidencia: `state_json_invalido.json` y `state_fuera_de_contrato.json` (locales, no van al repositorio).
  - Comprobación de consulta con identificador nuevo (Florencia): se creó `inbox/consulta_017.txt` y se ejecutó el procesador. En `data/state.json` se agregó `consulta_017` con estado `resolved` y las consultas `consulta_001` a `consulta_016` conservaron sus registros.
  - README (Florencia): instrucciones más detalladas para importar el workflow, elegir la credencial de Gemini, usar la URL de producción del Webhook, ejecutar el procesador en Windows (`py processor.py`) y Linux, entender los tres estados, procesar todo desde cero y agregar una consulta nueva. Se subió a la rama `florencia` para revisión.
  - Se completaron en `docs/pruebas.md` las secciones «Comparación de una mejora» y «Limitaciones» y las filas de las dos comprobaciones nuevas, y se actualizaron `docs/diseno.md` (sección 8 y riesgos), `docs/ia_responsable.md` (riesgos 2, 4, 6, 8 y 15, y el nuevo riesgo 17) y el README (Deborah).
- **Decisiones y motivos:**
  - La v2 se registra tal como salió, con la regresión incluida, en lugar de ajustar el prompt otra vez antes de comparar: la Tarea 5 pide medir el efecto de un cambio, y un segundo ajuste mezclaría los efectos.
  - Conservar o no la v2: [A decidir] (las tres). Propuesta: conservarla, porque corrige el desvío más grave (responder sin información publicada), y registrar la 014 como efecto no buscado.
  - Retry On Fail en el nodo de Gemini queda desactivado, como propuso Romina y acordó el equipo, porque `processor.py` ya reintenta las consultas en `error`; así no se duplican los mecanismos de reintento, no se consume cuota de Gemini de más y no cambian las condiciones con las que se evalúa la v2.
  - Las comprobaciones se hacen en un entorno aparte (workflow de prueba y `data/prueba/`) o con un identificador nuevo, para no modificar los resultados ya registrados.
  - La configuración local y los archivos de estado de las pruebas quedan en la copia de trabajo de cada una, sin subirlos al repositorio.
- **Dificultades y cómo se investigaron:**
  - La 014 se derivaba bien con la v1 y dejó de hacerlo con la v2. Hay dos explicaciones posibles: el refuerzo de la regla 5 hizo que el modelo tome una frase explícita de la base como respuesta aunque derive el tema a una persona, o es una variación entre ejecuciones, porque la temperatura no está fijada. Para distinguirlas, se repitió la 014 cuatro veces con la v2. Todas devolvieron HTTP 200 y el mismo estado resolved. No se pudo determinar la causa con certeza.
  - Al ejecutar `py processor.py` la primera vez dio error porque la terminal estaba dentro de la carpeta `inbox`. Se resolvió volviendo a la carpeta principal (`cd ..`) y ejecutando de nuevo.
- **Uso de IA o ayuda externa y cómo se verificó:** Claude comparó el JSON de la v2 con los esperados de `docs/pruebas.md` y con la línea de base, señaló la regresión de la 014 y redactó las actualizaciones de los documentos. Verificación: [A completar]. Florencia usó ChatGPT para revisar y organizar las instrucciones del README y orientar la prueba de la 017; se verificó ejecutando el procesador y revisando `data/state.json`. Romina utilizó ChatGPT para preparar el PDF de resultados, orientar las pruebas e interpretar las respuestas HTTP y JSON. Verificó los resultados mediante curl, la terminal y los archivos de estado.
- **Material generado que se corrigió o descartó y motivo:** [A completar]
- **Próximos pasos y responsables:** repetir la 014 sola con la v2 dos o tres veces (Romina). Subir `workflow.json` v2 por pull request (Romina). Decidir si se conserva la v2 y qué hacer con las categorías (las tres). Probar el pull request de la v2 antes de mezclarlo (Deborah). Revisar los cambios del README de la rama `florencia` e integrarlos en `main` (Deborah).

### 11 de diciembre de 2026 · Entrega del workflow v2 y cierre de documentación

- **Fecha y participantes:** 11/12/2026. Romina (bloque B).
- **Propósito de la sesión:** entregar el workflow v2 y completar la documentación técnica del bloque.
- **Cambios realizados y evidencia asociada:**
  - Se creó el commit `cee5cad`, que incluye únicamente `workflow.json`.
  - Se publicó el commit en `romina-b-workflow` y se abrió el PR #4 hacia `main`.
  - GitHub indicó que el PR no presenta conflictos con la rama de destino.
  - Se verificó que Retry On Fail está desactivado en el workflow exportado.
  - Se actualizaron las decisiones técnicas, los resultados comparativos y las limitaciones en `docs/diseno.md` y `docs/ia_responsable.md`.
- **Decisiones y motivos:** mantener Retry On Fail desactivado, dado que Python permite recuperar las consultas fallidas en una ejecución posterior. No alterar la configuración evaluada en la v2.
- **Dificultades y cómo se investigaron:** se separó la entrega urgente del workflow de los cambios de documentación para facilitar la revisión del PR #4.
- **Uso de IA o ayuda externa y cómo se verificó:** Romina utilizó ChatGPT como apoyo para los comandos de Git y la actualización de los documentos. La subida se verificó mediante la terminal y GitHub; las modificaciones documentales deben revisarse con git diff antes de publicarlas.
- **Material generado que se corrigió o descartó y motivo:** se evitó una nueva modificación del prompt para conservar la versión evaluada.
- **Próximos pasos y responsables:** revisión del PR #4 por Florencia, integración en main tras la aprobación, revisión cruzada del bloque C y preparación de la defensa.
