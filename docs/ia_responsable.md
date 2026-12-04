# Uso responsable de IA

Proyecto integrador · Sistema inteligente de gestión de consultas (Centro Horizonte)
Versión 1 (borrador para revisar en equipo) · 2 de diciembre de 2026

> **Qué es este archivo.** Es el documento de trabajo del equipo sobre IA responsable, armado con los criterios de `recursos/ia_responsable.md` (aplicar equidad, justicia y transparencia a aspectos concretos del sistema, con evidencia del desarrollo y de las pruebas). La consigna pide que el análisis figure en la sección **"Uso responsable de IA" de `docs/diseno.md`**: cuando esté cerrado, se copia allí (o se resume y se enlaza a este archivo). Para no duplicar contenido, los resultados se citan de `docs/pruebas.md` y las decisiones de `docs/bitacora.md`.
>
> **Cómo leerlo.** Lo que ya se puede afirmar a partir de la consigna, la especificación y la base de conocimiento está escrito. Lo que depende del sistema todavía no construido o de las pruebas está marcado **[Pendiente]**, con la tarea en la que se completa. Ninguna fila del análisis de riesgos se da por "implementada" hasta que haya evidencia (código, captura o caso de prueba).

## Datos

### Qué documentación y consultas usa el sistema

- **Documentación:** un único archivo, `knowledge/knowledge_base.md`, con cinco secciones identificables (`institucion`, `cursos`, `inscripciones`, `calendario`, `certificaciones`). Es información **ficticia y sintética** del Centro Horizonte.
- **Consultas:** las 12 consultas sintéticas de `inbox/` (`consulta_001` a `consulta_012`) y los casos propios que agregue el equipo **[Pendiente: Tarea 4, `docs/pruebas.md`]**.
- **La base se usa como contexto, no para entrenar.** n8n incluye el documento completo en el prompt de cada llamada a `gemini-3.5-flash-lite`. El modelo no se entrena ni se ajusta con estos datos; si la base cambia, el cambio se refleja en la siguiente consulta sin otro paso (ver decisión 3 de `diseno.md`).

### Qué información falta o puede resultar ambigua

Ejemplos concretos encontrados al leer la base contra el inbox:

| Vacío o ambigüedad | Sección | Consulta afectada | Por qué importa |
|---|---|---|---|
| Hay tres cursos con duraciones distintas (8, 6 y 4 semanas) y la consulta no dice cuál | `cursos` | `consulta_012` ("¿Cuánto dura el curso?") | Si el modelo asume Programación Inicial, da un dato correcto para otro curso y la persona no se entera de la suposición |
| No hay fechas ni horarios para actividades presenciales ni inicios en enero de 2027 | `calendario`, `cursos` | `consulta_009`, `consulta_011` | "No hay información publicada" no equivale a "no habrá": responder "no" sería afirmar algo que la base no dice |
| No hay información sobre pagos en cuotas | `inscripciones` | `consulta_010` | La parte de inscripción sí tiene respuesta; la de cuotas no, y una respuesta parcial podría leerse como completa |
| Solo Programación Inicial dice explícitamente que es gratuito | `cursos` | Casos propios **[Pendiente]** | Si alguien pregunta por el costo de Herramientas Digitales, el modelo podría generalizar la gratuidad |
| "Horarios" no es una fuente: los días y horas están en `calendario` | `calendario` | `consulta_002`, `consulta_007` | La categoría `horarios` se respalda con la fuente `calendario`; si no se explica en el prompt, puede haber errores de contrato o de clasificación |
| Convenios empresariales, contrataciones especiales y casos excepcionales de constancias se reservan a atención humana | `institucion`, `certificaciones` | Casos propios **[Pendiente]** | El modelo debe derivar aunque "sepa" responder |

### Sesgos, vacíos y limitaciones que podrían afectar las respuestas

- **Conocimiento previo del modelo.** Gemini tiene conocimiento general sobre cursos, constancias y certificaciones. Si el prompt no lo restringe, puede completar vacíos con datos plausibles que no están en la base (por ejemplo, decir que la constancia "tiene validez internacional" o inventar un precio).
- **Forma de escribir.** Las 12 consultas del inbox están bien redactadas, con tildes y en español neutro. Una persona que escribe con errores de ortografía, en forma coloquial, en otro idioma o con poca información podría recibir un trato peor (más derivaciones o una clasificación errónea). Esto es un tema de **equidad**: el sistema no debería favorecer a quien escribe "mejor". **[Pendiente: incluir al menos un caso propio con errores de escritura o registro informal y comparar el resultado con la versión bien escrita.]**
- **Base pequeña y cerrada.** Con cinco secciones, muchas preguntas razonables quedan sin respuesta. La consecuencia esperada es una tasa alta de `needs_review`, que es correcta según la política pero traslada trabajo al equipo humano.
- **Variabilidad del modelo.** La misma consulta puede recibir respuestas distintas en dos ejecuciones. **[A decidir en `diseno.md`, decisión 3: temperatura baja y salida JSON.]**

### Cómo reconoce el sistema que no tiene información suficiente

- El prompt incluye la política de la especificación: si falta información, la pregunta es ambigua, alguna parte no se puede resolver, el tema está fuera de alcance o la base reserva la gestión a una persona, el resultado es `needs_review` con un `reason` que explica qué falta.
- Para consultas con varias partes, si una requiere revisión se deriva el conjunto (`consulta_009`, `consulta_010`).
- Python no juzga el contenido, pero sí rechaza como `error` una respuesta incoherente (por ejemplo, `resolved` sin fuentes o `needs_review` con `answer`).
- **[Pendiente: Tarea 4.]** Comprobar en `docs/pruebas.md` si el modelo efectivamente deriva las consultas 009, 010, 011 y 012, y anotar las que resolvió de más.

## Herramientas y procesos

### Tecnologías, modelo y fuentes

| Componente | Herramienta | Rol |
|---|---|---|
| Procesador | Python 3.11 o posterior, solo biblioteca estándar, con `http_client.py` del starter | Lee el inbox, mantiene el estado, valida el contrato, registra errores |
| Workflow | n8n 2.46.5 local en Docker (`compose.yaml` del starter) | Recibe la consulta, lee la base, arma el prompt, llama al modelo, devuelve el contrato |
| Modelo | `gemini-3.5-flash-lite` mediante Gemini API (capa gratuita de Google AI Studio) | Clasifica, decide `resolved` o `needs_review` y redacta la respuesta o el motivo |
| Fuente | `knowledge/knowledge_base.md` | Única fuente de verdad |

**IA usada durante el desarrollo (no forma parte del sistema):** Claude y Gemini para organizar el plan, los bloques de trabajo y los borradores de documentación; Gemini para las infografías. El detalle por sesión está en `docs/bitacora.md` (entradas del 30/11, 1/12 y 2/12).

### Decisiones relevantes y por qué

Las decisiones técnicas están justificadas en `docs/diseno.md`. Las que tienen relación directa con IA responsable son:

- **Documento completo en el prompt, sin RAG** (decisión 3): con una base corta, el modelo ve todo el contexto y no depende de que una búsqueda elija bien los fragmentos. Además, RAG está fuera del alcance de la consigna.
- **Prohibición de usar conocimiento general** (decisión 3): se descartó dejar que el modelo complete con lo que "sabe", porque produce datos inventados.
- **Política "no publicado ≠ no existe"** (decisión 3): evita que el sistema cierre una consulta sobre disponibilidad futura con una negativa que la base no respalda.
- **n8n sobrescribe el `id` y Python valida el contrato** (decisión 4): no se confía en que el modelo copie bien los datos estructurales.
- **El estado `error` lo decide Python, no el modelo** (decisión 6): un fallo técnico nunca se disfraza de respuesta.

### Cómo se verifican las respuestas del sistema

- **Antes de ejecutar:** el equipo registra en `docs/pruebas.md` el resultado esperado de cada consulta (estado, categoría y fuentes). **[Pendiente: Tarea 2, plazo interno 5/12.]** Registrarlo antes evita ajustar el criterio a lo que devolvió el modelo.
- **Después de ejecutar:** se compara cada resultado con el esperado y se revisa a mano que las fuentes citadas respalden de verdad cada afirmación de `answer` (Python solo comprueba que las fuentes sean válidas, no que sean ciertas). **[Pendiente: Tarea 4.]**
- **Comparación antes/después de la mejora** con las mismas 12 consultas. **[Pendiente: Tarea 5.]**

### Cómo se verifica el material generado con IA durante el desarrollo

- Todo borrador generado con IA (plan, bloques de trabajo, `diseno.md`, este documento) se contrasta con la consigna, `especificacion_tecnica.md`, `criterios_evaluacion.md` y `knowledge_base.md` antes de aceptarlo.
- En la bitácora se registra qué se conservó, qué se corrigió o descartó y por qué. Ejemplos ya registrados: se descartó la cuenta de n8n Cloud que proponía el borrador del plan (la consigna pide n8n local en Docker) y se quitó del plan la asignación de personas a los bloques porque no estaba acordada.
- Las infografías de Gemini se revisan contra un texto de referencia (`Infografias/Texto correcto de las infografias.md`). **[Pendiente: anotar en la bitácora qué errores de texto o fechas aparecieron y cómo se corrigieron.]**
- El código generado con ayuda de IA, si lo hay, pasa por la revisión cruzada entre bloques antes de integrarse, y quien lo integra debe poder explicarlo en la defensa.

### Evidencias que explican los cambios

- Entradas fechadas en `docs/bitacora.md`.
- Historial de cambios de `docs/diseno.md`.
- **[Pendiente: Tareas 3 y 5.]** Versiones del prompt (guardar cada versión con fecha y el motivo del cambio) y exportaciones de `workflow.json`.

## Seguridad y privacidad

### Qué se envía a Gemini y qué se guarda localmente

| Dato | Dónde va | Dónde queda |
|---|---|---|
| Texto de la consulta | Python → n8n (local) → Gemini API (servicio externo de Google) | `inbox/*.txt` (local) |
| Base de conocimiento completa | n8n → Gemini API en cada llamada | `knowledge/` (local, montada en el contenedor como solo lectura) |
| Resultado de cada consulta | Gemini → n8n → Python | `data/state.json` (local, no se publica) |
| Historial de ejecuciones de n8n | No sale del equipo | Volumen Docker `n8n_data` (local) |
| Clave de la API de Gemini | Solo en la credencial de n8n | Base interna de n8n en el volumen `n8n_data` |

Todo lo que se envía hoy es sintético. Aun así, la consulta y la base **salen de la computadora** hacia Google en cada llamada. Según los términos adicionales de la Gemini API, en la capa gratuita Google puede usar el contenido enviado para mejorar sus productos y puede haber revisión humana, por lo que recomiendan no enviar información sensible o personal ([términos de la Gemini API](https://ai.google.dev/gemini-api/terms)). **[Pendiente: confirmar el texto vigente de los términos antes de la entrega y citar la fecha de consulta.]**

### Cómo se protegen las claves y credenciales

- La clave de Gemini vive **solo** en la credencial de n8n. No va en `processor.py`, `config.json`, el prompt, `workflow.json` ni en las capturas, como pide `guia_de_inicio.md`.
- `config.json` solo tiene la URL del Webhook y rutas (formato de `config.example.json`), sin claves.
- n8n escucha solo en `127.0.0.1` (definido en `compose.yaml`), así que el Webhook no es accesible desde otras máquinas de la red.
- `N8N_RESTRICT_FILE_ACCESS_TO=/files/knowledge` limita los archivos que el workflow puede leer, y la carpeta está montada como solo lectura.
- Cada integrante usa su clave individual y no la comparte por chat ni por el repositorio.

### Cómo se verifica que la entrega no exponga información sensible

**[Pendiente: Tarea 6, antes de entregar.]** Lista de control propuesta:

- [ ] Buscar en el repositorio cadenas típicas de clave (por ejemplo, `AIza`) y la palabra `key` en `workflow.json` exportado.
- [ ] Confirmar que `workflow.json` referencia la credencial por nombre y no incluye su valor.
- [ ] Confirmar que `config.json` y `data/state.json` no están en el repositorio (`.gitignore`) y que solo se publica `config.example.json`.
- [ ] Revisar cada captura: sin claves, sin correos o nombres personales, sin pestañas del navegador con cuentas abiertas.
- [ ] Revisar que la bitácora y la presentación no incluyan datos personales más allá de los nombres del equipo.

### Riesgos adicionales si el sistema usara datos reales

- **Datos personales enviados a un tercero.** Una consulta real puede incluir nombre, correo, edad o situaciones personales (por ejemplo, `consulta_009` menciona la edad: una persona menor de 18 años). Enviarlas a un servicio externo requeriría informar a las personas, minimizar lo que se envía y elegir una modalidad de servicio cuyos términos no permitan usar los datos para mejorar productos. En Uruguay, además, rige la Ley 18.331 de protección de datos personales.
- **Conservación.** `data/state.json` y el historial de n8n guardarían las consultas sin plazo de borrado. Haría falta definir quién accede y cuánto tiempo se conservan.
- **Base de conocimiento real.** Podría contener información interna que no debería enviarse completa en cada prompt.
- **Decisiones con consecuencias.** Una respuesta errónea sobre fechas de inscripción o requisitos podría hacer que una persona pierda un lugar.

## Funcionalidades y limitaciones

### Qué hace el sistema y qué queda fuera

- **Hace:** responde preguntas sobre cursos, inscripciones, calendario, constancias y la institución **solo** con hechos explícitos de la base, y deriva todo lo demás a una persona con un motivo.
- **No hace:** no decide inscripciones ni excepciones, no gestiona pagos ni convenios, no envía correos, no tiene interfaz para el público y no conoce nada fuera de la base. Ver "Límites" en `diseno.md`.

### Cómo comunica que una consulta necesita revisión humana

- Con `status: needs_review`, `answer: null` y un `reason` que explica qué falta o por qué la gestión corresponde a una persona.
- **[Pendiente: Tarea 3.]** Pedir en el prompt que `reason` sea comprensible para el equipo administrativo (qué parte no se pudo responder y con qué sección se intentó) y no una frase genérica como "información insuficiente".

### Consultas ambiguas, incompletas o escritas de otra forma

- **Ambiguas:** `consulta_012` es el caso de referencia. Lo esperado es derivar y que `reason` diga que hay tres cursos con duraciones distintas.
- **Vacías:** Python registra `error` sin llamar a n8n (decisión 6).
- **Con varias partes:** se deriva el conjunto si alguna parte no tiene respuesta (`consulta_009`, `consulta_010`).
- **Escritas de forma diferente:** **[Pendiente: Tarea 4.]** Casos propios sugeridos para probar equidad y robustez:
  - La misma pregunta de `consulta_004` escrita sin tildes y en registro informal (por ejemplo, "programacion inicial es gratis?").
  - Una pregunta en inglés o en portugués sobre un tema que sí está en la base.
  - Una pregunta con un dato incorrecto en la premisa (por ejemplo, "¿El curso presencial de marzo empieza el 9?").
  - Una pregunta reservada a atención humana (convenio empresarial o caso excepcional de constancia).
  - Una pregunta fuera de alcance (asesoramiento migratorio).

### Cómo se comunicarían las limitaciones a una persona usuaria

**[A decidir en equipo]** Texto propuesto para el README y la presentación:

> Este prototipo responde solo con la información publicada por el Centro Horizonte. Si la información no está publicada, o si tu consulta necesita que la vea una persona, la deriva al equipo administrativo con el motivo. Puede equivocarse: ante una decisión importante (inscripción, plazos, constancias), confirmá por correo a consultas@centrohorizonte.example.

Para el equipo administrativo que use el sistema: una consulta `resolved` no fue revisada por una persona. Se recomienda revisar una muestra de las resueltas para detectar respuestas mal fundamentadas.

## Análisis de riesgos y propuestas de mejora

Estado de cada medida:

- **Prevista:** decidida en el diseño, todavía no construida.
- **Implementada:** existe en código, workflow o prompt, con evidencia citada.
- **Pendiente:** mejora identificada que no se va a construir o que queda para después.

Al 2 de diciembre todavía no hay sistema construido, así que ninguna medida figura como implementada. La columna "Evidencia" se completa con casos de `docs/pruebas.md` en las Tareas 4 y 5 (cierre entre las tres el 12 de diciembre).

| # | Riesgo o limitación concreta | Consecuencia y a quién afecta | Evidencia | Medida | Estado |
|---|---|---|---|---|---|
| 1 | Gemini afirma un dato que no está en la base (precio, validez de la constancia, fechas) | Una persona recibe información falsa y toma decisiones con ella; la institución pierde confianza | Base: `certificaciones` dice que la constancia no equivale a título ni es internacional. **[Pendiente: caso de `pruebas.md`]** | Regla en el prompt de usar solo hechos explícitos; `resolved` exige al menos una fuente válida (validación en Python); revisión manual de fuentes en las pruebas | Prevista |
| 2 | Se interpreta "no hay información publicada" como "no existe" | Una persona deja de esperar un curso que tal vez se ofrezca, o se le niega algo sin fundamento | `consulta_011` y `consulta_009` (presenciales en enero de 2027); política de la especificación | Política explícita en el prompt; esperado `needs_review` registrado antes de ejecutar | Prevista |
| 3 | Una consulta ambigua se responde suponiendo un curso | La persona recibe la duración de otro curso sin saberlo | `consulta_012` | Regla de derivar si la consulta puede referirse a más de un curso; `reason` que nombre la ambigüedad | Prevista |
| 4 | Una consulta con varias partes se marca `resolved` respondiendo solo la parte conocida | La persona cree que su pregunta está atendida y la parte sin respuesta (cuotas, presenciales) queda sin derivar | `consulta_009`, `consulta_010` | Regla de derivar el conjunto; comprobación en pruebas | Prevista |
| 5 | Quien escribe con errores, en registro informal o en otro idioma recibe peor trato | Inequidad: se perjudica a personas con menos habilidades de escritura o hablantes de otras lenguas | **[Pendiente: casos propios de `pruebas.md`]** | Casos de prueba con variantes de escritura; instrucción en el prompt de interpretar la intención sin penalizar la forma | Pendiente |
| 6 | Derivación excesiva (el modelo deriva consultas que tenían respuesta) | Más carga para el equipo humano y respuestas más lentas para las personas | **[Pendiente: comparar con los esperados]** | Medir cuántas `needs_review` eran `resolved` esperadas; ajustar el prompt en la mejora si el número es alto | Pendiente |
| 7 | Las fuentes citadas son válidas pero no respaldan la respuesta | La validación automática da por buena una respuesta sin fundamento real (falsa transparencia) | Especificación: la fuente debe "respaldar realmente" la afirmación; Python solo valida el formato | Revisión manual de fuentes en todas las `resolved` de las pruebas | Prevista |
| 8 | Respuestas distintas para la misma consulta entre ejecuciones | Trato desigual entre personas con la misma pregunta; la comparación antes/después pierde validez | **[Pendiente: repetir al menos una consulta]** | Temperatura baja y salida JSON (decisión 3, a decidir) | Pendiente |
| 9 | La clave de Gemini queda expuesta en `workflow.json`, capturas o el repositorio | Uso indebido de la cuenta de la integrante; cuota consumida por terceros | `guia_de_inicio.md` | Clave solo en la credencial de n8n; lista de control antes de entregar | Prevista |
| 10 | Un fallo técnico o de cuota se confunde con una respuesta | Una consulta queda sin atender sin que nadie lo note | Especificación: `error` lo registra Python; `compose.yaml` (tiempo máximo de 60 s) | Estado `error` con motivo, reintento una vez por ejecución, resumen al final | Prevista |
| 11 | El equipo administrativo confía en las `resolved` sin revisarlas (sesgo de automatización) | Errores del modelo llegan a las personas sin control humano | Riesgo general del uso de LLM aplicado a este flujo | Comunicar las limitaciones (texto propuesto arriba); recomendar revisión por muestreo | Pendiente |
| 12 | Con datos reales, consultas con datos personales (incluidas personas menores de 18) se envían a un servicio externo | Exposición de datos personales; incumplimiento de la normativa | `consulta_009`; términos de la Gemini API | Fuera del alcance del prototipo (solo datos sintéticos). Para un uso real: consentimiento, minimización y servicio con condiciones de datos adecuadas | Pendiente |

## Pendientes de este documento

| Qué falta | Cuándo | Quién |
|---|---|---|
| Completar la evidencia de cada riesgo con casos de `pruebas.md` y actualizar el estado | Tareas 4 y 5 (hasta el 12/12) | Las tres |
| Incorporar las decisiones del prompt y sus versiones | Tarea 3 | Bloque B |
| Confirmar la validación del contrato y el manejo de `error` en el código | Tarea 3 | Bloque A |
| Agregar los casos propios de equidad y robustez | Tarea 4 | Bloque C |
| Ejecutar la lista de control de seguridad antes de entregar | Tarea 6 | Las tres |
| Copiar o resumir este análisis en la sección "Uso responsable de IA" de `diseno.md` | Antes del 14/12 | Las tres |

**Uso de IA en este documento:** este borrador se redactó con ayuda de IA (Claude) a partir de `recursos/ia_responsable.md`, la especificación técnica, la base de conocimiento, el inbox, `diseno.md` y la bitácora. El equipo debe verificarlo contra esas fuentes, corregir lo que no comparta y registrar en la bitácora qué se conservó, qué se cambió y por qué.
