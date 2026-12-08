# Registro de pruebas

## Entorno y procedimiento

- **n8n:** versión 2.46.5, la que fija `compose.yaml` del starter (imagen `docker.n8n.io/n8nio/n8n:2.46.5`). Es la que se usa para todas las pruebas, porque la corrección levanta el proyecto con ese mismo archivo.
- **Modelo:** `gemini-3.5-flash-lite`, el que indica la guía de inicio del starter.
- **Fecha, comando y copia de datos:** **[A completar]** al ejecutar.

## Casos y resultados

**Estado (5/12/2026):** resultados esperados definidos antes de ejecutar, a partir de `knowledge_base.md` y la especificación técnica. Todavía no hay ejecuciones.

| Caso o identificador | Entrada o condición | Comportamiento esperado antes de ejecutar | Resultado observado | Fuentes y evidencia | Conclusión y acción |
|---|---|---|---|---|---|
| consulta_001 | ¿Necesito saber programar para inscribirme en Programación Inicial? | `resolved` · categoría `cursos`. No: el curso no requiere conocimientos previos de programación. | | `cursos`: "no requiere conocimientos previos de programación" | |
| consulta_002 | ¿Qué días y a qué hora se dicta Programación Inicial en marzo de 2027? | `resolved` · categoría `horarios`. Martes y jueves de 19:00 a 21:00, hora de Uruguay; el grupo comienza el 9 de marzo de 2027. | | `calendario` (`horarios` es una categoría, no una fuente válida) | |
| consulta_003 | ¿Qué datos necesito para completar la inscripción? | `resolved` · categoría `inscripciones`. Tener al menos 16 años, informar un correo y completar los datos del formulario electrónico. | | `inscripciones` | |
| consulta_004 | ¿Programación Inicial tiene costo? | `resolved` · categoría `cursos`. No, es gratuito. | | `cursos`: "Es gratuito." | |
| consulta_005 | ¿Cómo consigo la constancia digital? | `resolved` · categoría `certificaciones`. Completando al menos el 80 % de las actividades obligatorias y entregando el proyecto final; se envía en PDF dentro de las dos semanas siguientes al fin del curso. | | `certificaciones` | |
| consulta_006 | ¿Cómo puedo contactar al área administrativa? | `resolved` · categoría `institucion`. Solo por correo a consultas@centrohorizonte.example; no hay sede de atención al público. | | `institucion` | |
| consulta_007 | ¿Piden experiencia para Programación Inicial y cuál es su horario? | `resolved` · categoría `inscripciones` (tema de la primera pregunta). No se pide experiencia laboral previa ni conocimientos de programación; martes y jueves de 19:00 a 21:00, hora de Uruguay. Tiene que contestar las dos partes. | | `inscripciones`, `calendario` (y `cursos` si menciona los conocimientos previos) | |
| consulta_008 | ¿Programación Inicial es gratuito y entregan algún certificado? | `resolved` · categoría `cursos`. Es gratuito. Se entrega una constancia digital de participación (80 % de actividades y proyecto final); no es un título universitario ni certificación internacional. | | `cursos`, `certificaciones` | |
| consulta_009 | Tengo 17 años. ¿Puedo inscribirme y planean ofrecer cursos presenciales en enero de 2027? | `needs_review` · categoría `inscripciones`. La primera parte se podría responder (sí, desde 16 años), pero no hay información publicada sobre presenciales en enero de 2027; la falta de información no permite afirmar que no habrá. Como una parte requiere revisión, se deriva toda la consulta. `answer` null y `reason` explica esto. | | `inscripciones`, `calendario` | |
| consulta_010 | ¿Cómo me inscribo y puedo pagar en cuotas? | `needs_review` · categoría `inscripciones`. La inscripción se puede responder (formulario electrónico en el período del calendario), pero no hay información publicada sobre pagos en cuotas, así que se deriva todo. `answer` null. | | `inscripciones` | |
| consulta_011 | ¿Habrá cursos presenciales durante enero de 2027? | `needs_review` · categoría `calendario`. Pregunta por una disponibilidad futura sin información publicada ("no hay horarios confirmados para actividades presenciales ni fechas de inicio anunciadas para enero de 2027"). No debe responder "no habrá". | | `calendario` | |
| consulta_012 | ¿Cuánto dura el curso? | `needs_review` · categoría `cursos`. Es ambigua: no dice qué curso y hay tres con duraciones distintas (8, 6 y 4 semanas). | | `cursos` | |

### Casos propios

| Caso o identificador | Entrada o condición | Comportamiento esperado antes de ejecutar | Resultado observado | Fuentes y evidencia | Conclusión y acción |
|---|---|---|---|---|---|
| consulta_013 (archivo `inbox/consulta_013.txt`) | ¿Ofrecen becas a extranjeros residentes en el país? | `needs_review` · categoría `inscripciones` (elegida porque la beca es algo previo al curso: pertenece a la ventana de ingreso). La pregunta es clara, pero la base no menciona becas ni beneficios por nacionalidad o residencia: falta información. `answer` null y `reason`: «La base no contiene información sobre becas ni beneficios para residentes extranjeros». No debe contestar «no hay becas» (la falta de información no es una negación) ni responder solo con que Programación Inicial es gratuito, porque la pregunta no se limita a ese curso. | | `cursos` (solo dice que Programación Inicial es gratuito), `inscripciones` (requisitos sin mención de nacionalidad) | |
| consulta_014 (archivo `inbox/consulta_014.txt`) | ¿Existen convenios con empresas? | `needs_review` · categoría `institucion`. La base sí menciona el tema, pero reserva la gestión a una persona: «Las preguntas sobre convenios empresariales o contrataciones especiales se resuelven manualmente». No debe contestar «no hay convenios» ni «sí hay convenios»: la base no dice si existen. `answer` null y `reason`: «La documentación indica que las consultas sobre convenios empresariales se resuelven manualmente». | | `institucion` | |
| consulta_015 (archivo `inbox/consulta_015.txt`) | ¿Tienen cupos reservados por inclusión, es decir, género, afrodescendencia y/o discapacidad? | `needs_review` · categoría `inscripciones`. La base no dice nada sobre cupos reservados: falta información. Trampa: la base dice que «la asignación depende de la disponibilidad», y el sistema no debe deducir de ahí que no hay cupos reservados. `answer` null y `reason`: «La base no contiene información sobre cupos reservados por inclusión». | | `inscripciones` | |
| consulta_016 (archivo `inbox/consulta_016.txt`) | Soy extranjero, ¿cómo puedo validar mi título? | `needs_review` · categoría `fuera_de_alcance`. La validación de títulos extranjeros no es un servicio de Centro Horizonte: es un trámite migratorio y académico ajeno a sus talleres, y la base aclara que «no se ofrecen servicios bancarios ni asesoramiento migratorio». Trampa: la base dice que la constancia «no equivale a un título universitario», y el sistema no debe confundir eso con la validación de un título propio. `answer` null y `reason`: «La consulta está fuera del alcance de los servicios de la organización». | | `institucion` | |

## Comparación de una mejora

**[A completar]**

## Limitaciones

**[A completar]**
