# Bitácora del equipo

Proyecto integrador · Sistema inteligente de gestión de consultas (Centro Horizonte)
Desarrollo del 1 al 14 de diciembre de 2026 · Defensa el 15 de diciembre de 2026

## Integrantes y acuerdos

**Integrantes:** (completar con los tres nombres)

**Responsabilidades iniciales:** el trabajo se divide en tres bloques de carga pareja, unas 28 horas cada uno. Qué integrante toma cada bloque se define en equipo (previsto para el 2 de diciembre).

| Bloque | Contenido | Entregables | Responsable |
|---|---|---|---|
| A · Procesador Python | Lectura del inbox y la configuración, estado JSON (`data/state.json`), validación del contrato, errores y reintentos | `processor.py`, `config.example.json`, comandos de ejecución en el README | a definir |
| B · Workflow n8n y Gemini | Webhook y Respond to Webhook, lectura de `knowledge_base.md`, prompt con la política de estados, gemini-3.5-flash-lite, implementación de la mejora | `workflow.json` sin credenciales, decisiones del prompt en `diseno.md` | a definir |
| C · Pruebas y documentación | Esperados de las 12 consultas, tres casos propios o más, comprobaciones técnicas, comparación antes/después | `docs/pruebas.md`, `presentacion/README.md`, estructura del README | a definir |

**Tareas compartidas:** cada integrante escribe su parte de `diseno.md` y registra sus sesiones y su uso de IA en esta bitácora. La elección de la mejora y los ensayos se hacen entre las tres.

**Revisión entre pares:** revisión cruzada de cada bloque. A revisa a B, B revisa a C y C revisa a A, mediante pull requests antes de integrar.

**Coordinación:** reuniones de 15 minutos día por medio. Control de carga el 6 de diciembre: cada bloque informa las horas que le faltan y, si alguno no llega al 8, se reparte. Quien se traba más de un día, avisa.

## Registro de trabajo

### 30 de noviembre de 2026 · Organización previa

- **Fecha y participantes:** 30/11/2026. Deborah.
- **Propósito de la sesión:** organizar el proyecto final antes del inicio formal, a partir de la consigna adelantada en la clase de presentación del integrador.
- **Cambios realizados y evidencia asociada:** primera versión del plan de trabajo (`Tareas del Proyecto/Plan de trabajo - Proyecto final.docx`) con el flujo Consultas → Python → n8n → Gemini → Resultado y una división en tres bloques.
- **Decisiones y motivos:** repartir el trabajo técnico en tres bloques parejos, de modo que las tareas de coordinación se sumen y no reemplacen trabajo técnico; así todas participan de forma activa y nadie queda recargada.
- **Dificultades y cómo se investigaron:** todavía no estaban publicadas las consignas oficiales, por lo que el plan se armó sobre la diapositiva de la consigna adelantada y quedó sujeto a revisión.
- **Uso de IA o ayuda externa y cómo se verificó:** se usó Claude para redactar el borrador del plan. Se contrastó con la diapositiva de la consigna y con los proyectos anteriores del curso (Python, n8n, Docker).
- **Material generado que se corrigió o descartó y motivo:** se descartó la creación de una cuenta de n8n Cloud prevista en el borrador, porque luego se confirmó que la consigna pide n8n local en Docker.
- **Próximos pasos y responsables:** revisar el plan con las consignas oficiales cuando se publiquen (las tres).

### 1 de diciembre de 2026 · Consignas oficiales y ajuste del plan

- **Fecha y participantes:** 01/12/2026. Deborah.
- **Propósito de la sesión:** leer las consignas oficiales (tareas 0 a 6 en la plataforma y starter v0.3.0) y ajustar el plan a ellas.
- **Cambios realizados y evidencia asociada:**
  - Lectura de `especificacion_tecnica.md`, `criterios_evaluacion.md`, `guia_de_inicio.md` y las tareas 0 a 6.
  - Plan de trabajo actualizado: calendario de plazos internos por tarea, recorrido de una consulta, los tres estados (`resolved`, `needs_review` y `error`) y bloques "a definir".
  - Tres infografías para el equipo (`Infografias/`): cronograma, distribución de bloques y mapa de la entrega, con una versión clara y tres opciones de estilo.
- **Decisiones y motivos:**
  - Se usa n8n 2.46.5 local en Docker y gemini-3.5-flash-lite, como pide la especificación. Python solo con la biblioteca estándar.
  - La asignación de bloques queda para una decisión del equipo (2/12), para que cada integrante elija con información completa.
  - Plazos internos con margen antes de la defensa: esperados previos el 5/12, control de carga el 6/12 y construcción terminada el 8/12, porque la plataforma no fija fechas por tarea.
  - La bitácora y el diseño se priorizan desde el primer día, porque bitácora, proceso y decisiones valen 45 de los 100 puntos.
- **Dificultades y cómo se investigaron:** las tareas de la plataforma no traen fechas. Se tomaron el período del 1 al 14 y la defensa del 15 de la presentación del integrador y se repartieron las tareas en ese rango.
- **Uso de IA o ayuda externa y cómo se verificó:** Claude ayudó a contrastar el plan con las consignas oficiales. Gemini generó las infografías. Se escribió un texto de referencia (`Infografias/Texto correcto de las infografias.md`) para revisar cada imagen contra las consignas y el plan.
- **Material generado que se corrigió o descartó y motivo:** (completar: qué errores de texto o fechas aparecieron en las infografías de Gemini y cómo se corrigieron). Se quitó del plan la asignación de personas a los bloques, porque todavía no estaba acordada.
- **Próximos pasos y responsables:** reunión del equipo para asignar los bloques A, B y C y empezar `docs/diseno.md` v1 (las tres, 2/12). Preparar el entorno (Tarea 1, 2 al 3/12).

### 1 de diciembre de 2026 · Primera sesión del equipo: lectura de la consigna y organización

- **Fecha y participantes:** 01/12/2026. Las tres integrantes (completar nombres).
- **Propósito de la sesión:** leer la consigna en equipo para empezar a discutir el diseño, estudiar los archivos del starter (ZIP `utec_integrador_starter_v0.3.0`) e identificar qué partes componen el sistema y cómo repartirlas.
- **Cambios realizados y evidencia asociada:**
  - Lectura conjunta de la consigna (Tarea 0) y de los archivos del starter: `README.md`, `guia_de_inicio.md`, `especificacion_tecnica.md`, `criterios_evaluacion.md`, `compose.yaml`, `http_client.py`, `inbox/`, `knowledge/knowledge_base.md` y `plantillas/`.
  - Identificación de las partes del sistema: procesador en Python, workflow de n8n con Gemini, y pruebas y documentación.
  - Borrador de `docs/diseno.md` v1 siguiendo la plantilla: problema y alcance, recorrido de una consulta con diagrama, responsabilidades de Python, n8n y Gemini, decisiones con su alternativa descartada, los casos de la Tarea 0 con consultas reales del inbox y bloques A, B y C sin responsables. Quedaron marcados como [A decidir] el tope de reintentos, la pausa entre consultas por la cuota de Gemini y la temperatura del modelo.
- **Decisiones y motivos:** (completar: qué acordaron sobre el diseño y el reparto, por ejemplo si adoptaron los tres bloques A, B y C y por qué).
- **Dificultades y cómo se investigaron:** (completar: dudas que surgieron al leer la consigna o los archivos y cómo las resolvieron).
- **Uso de IA o ayuda externa y cómo se verificó:** el borrador de `diseno.md` se generó con Claude a partir de la plantilla, la especificación técnica y los criterios. Lleva una nota que indica que el equipo debe verificarlo (completar: qué revisaron o cambiaron).
- **Material generado que se corrigió o descartó y motivo:** (completar, o "ninguno").
- **Próximos pasos y responsables:** (completar: qué quedó para la próxima sesión y quién lo hace).

### 2 de diciembre de 2026 · Recursos de IA responsable y detalle de cada bloque

- **Fecha y participantes:** 02/12/2026. Las tres integrantes (completar nombres).
- **Propósito de la sesión:** estudiar la carpeta de recursos para empezar un documento Markdown sobre el uso responsable de IA en el proyecto, detallar qué implica cada bloque de trabajo antes de asignarlos y comenzar las bases de todos los documentos entregables.
- **Cambios realizados y evidencia asociada:**
  - Estudio de la carpeta de recursos sobre IA responsable.
  - Borrador de `docs/ia_responsable.md`: sigue los cuatro aspectos del recurso (datos; herramientas y procesos; seguridad y privacidad; funcionalidades y limitaciones), usa ejemplos reales del inbox y de la base de conocimiento (por ejemplo, la consulta 012 es ambigua porque hay tres cursos con distinta duración) y cierra con una tabla de 12 riesgos. Las medidas figuran como "Prevista" o [Pendiente], porque el sistema todavía no está construido.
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
  - Los roles todavía no se asignaron. Primero se detalló qué implica cada uno para poder elegir con información completa (completar si hubo otro motivo).
- **Dificultades y cómo se investigaron:** la asignación de roles prevista para el 2/12 se pasó a la reunión del 3/12.
- **Uso de IA o ayuda externa y cómo se verificó:** se usaron Claude y Gemini para organizar cada parte, desglosando las tareas de cada rol además de la estructura general. Claude generó además los borradores de `ia_responsable.md`, `README.md`, `pruebas.md`, `presentacion/README.md` y los esqueletos de `processor.py` y `workflow.json`. Todo queda como borrador: se revisará en la reunión del 3/12 contra la consigna y la especificación técnica.
- **Material generado que se corrigió o descartó y motivo:** pendiente. Las modificaciones a la propuesta de la IA se definen en la reunión del 3/12 y se registran en esa entrada.
- **Próximos pasos y responsables:** reunión del 3/12 para establecer el reparto de los bloques A, B y C y hacer las modificaciones correspondientes al detalle de roles y a los borradores (las tres). Publicar el repositorio en GitHub como privado y sumar a las otras dos integrantes como colaboradoras. Antes del 14/12, integrar el análisis de `ia_responsable.md` en la sección correspondiente de `docs/diseno.md`, porque la consigna lo pide ahí. Revisar en equipo el borrador de `docs/diseno.md` v1 y preparar el entorno (Tarea 1).

<!--
Plantilla para nuevas entradas (copiar y completar):

### DD de diciembre de 2026 · Título corto

- **Fecha y participantes:**
- **Propósito de la sesión:**
- **Cambios realizados y evidencia asociada:**
- **Decisiones y motivos:**
- **Dificultades y cómo se investigaron:**
- **Uso de IA o ayuda externa y cómo se verificó:**
- **Material generado que se corrigió o descartó y motivo:**
- **Próximos pasos y responsables:**
-->
