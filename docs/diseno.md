# Diseño de la solución

Proyecto integrador · Sistema inteligente de gestión de consultas (Centro Horizonte)
Versión 1 (borrador para revisar en equipo) · 1 de diciembre de 2026

> Este documento es un borrador. Las partes marcadas con **[A completar]** o **[A decidir]** las resuelve el equipo. Cuando una decisión cambie durante el desarrollo, se actualiza aquí y se registra el motivo en `docs/bitacora.md`.

## Problema y alcance

### Qué resuelve el prototipo

El Centro Horizonte (institución ficticia) recibe consultas sobre cursos, inscripciones, horarios y constancias. El equipo administrativo necesita separar las consultas que se pueden contestar con la documentación institucional de las que requieren a una persona.

El prototipo:

1. Lee consultas desde archivos de texto (`inbox/consulta_*.txt`).
2. Las envía a un workflow de n8n que usa la base de conocimiento (`knowledge/knowledge_base.md`) y Gemini.
3. Recibe para cada consulta una respuesta fundamentada (`resolved`) o una derivación a revisión humana con su motivo (`needs_review`).
4. Guarda los resultados en un archivo de estado JSON y no vuelve a procesar las consultas ya finalizadas.
5. Registra como `error` los fallos técnicos, para reintentarlos en una ejecución posterior.

### Límites

- **Fuente única de verdad:** el sistema solo responde con hechos explícitos de `knowledge_base.md`. Si algo no está escrito ahí, no se afirma.
- **Datos:** solo datos sintéticos. No se usan datos reales ni se guardan claves en el código, el prompt, la configuración o las capturas.
- **Entorno local:** n8n 2.46.5 en Docker con el `compose.yaml` del starter; Python 3.11 o posterior, solo biblioteca estándar, ejecutado fuera del contenedor.
- **Ejecución por demanda:** el procesamiento empieza al ejecutar `processor.py`. No se vigila la carpeta de forma permanente.
- **Fuera del alcance (según la consigna):** interfaz gráfica, envío de correos, bases de datos externas, RAG, embeddings, agentes múltiples y despliegue público. Tampoco suman puntos, por lo que no se implementan.
- **Contenido de las consultas:** una consulta finalizada no se modifica manteniendo su identificador. Para una prueba nueva se usa un identificador nuevo.

## Recorrido de una consulta

### Diagrama

```mermaid
sequenceDiagram
    autonumber
    participant I as inbox/consulta_XXX.txt
    participant P as Python (processor.py)
    participant S as data/state.json
    participant N as n8n (workflow)
    participant K as knowledge_base.md
    participant G as Gemini (gemini-3.5-flash-lite)

    P->>S: Carga el estado (si no existe, diccionario vacío; si está corrupto, se detiene)
    P->>I: Lee cada .txt (id = nombre sin extensión)
    Note over P: Si el id ya está resolved o needs_review, lo saltea.<br/>Si el texto está vacío, registra error sin enviarlo.
    P->>N: POST al Webhook {"id", "question"} con call_n8n
    N->>K: Lee /files/knowledge/knowledge_base.md y extrae el texto
    N->>G: Prompt = política + documento completo + consulta
    G-->>N: JSON con category, status, answer, reason, sources
    N-->>P: Respond to Webhook con el objeto del contrato (id = el recibido)
    Note over P: Valida el contrato. Si falla la conexión,<br/>el JSON o el contrato, registra error con motivo.
    P->>S: Guarda el resultado de esa consulta
```

Versión en texto del mismo recorrido:

**archivo `.txt` → Python → n8n → (base de conocimiento + Gemini) → n8n → Python → `data/state.json`**

1. Python lee la configuración (`config.json`, con el formato de `config.example.json`) y carga `data/state.json`.
2. Recorre `inbox/` en orden de nombre. El identificador es el nombre del archivo sin `.txt`.
3. Si el identificador ya está `resolved` o `needs_review`, no lo envía. Si está en `error` o es nuevo, lo procesa.
4. Si el texto está vacío (o solo tiene espacios), registra `error` sin llamar a n8n.
5. Envía `{"id": ..., "question": ...}` al Webhook de producción con `call_n8n`.
6. n8n lee la base de conocimiento, arma el prompt y llama a Gemini.
7. n8n interpreta la respuesta del modelo, fija el `id` recibido y devuelve el objeto de seis campos.
8. Python valida el contrato. Si es válido, guarda el resultado; si no, guarda `error` con el motivo.
9. Python escribe el archivo de estado después de cada consulta y, al final, muestra un resumen (cuántas `resolved`, `needs_review`, `error` y salteadas).

### Responsabilidades de cada componente

| Componente | Hace | No hace |
|---|---|---|
| **Python** (`processor.py` + `http_client.py`) | Lee configuración y archivos; decide qué consultas enviar; llama al Webhook; valida el contrato (campos, tipos, valores permitidos, id, coherencia entre `status`, `answer`, `reason` y `sources`); mantiene y persiste el diccionario de estados; registra los `error` técnicos y permite reintentarlos | No clasifica ni responde consultas. No juzga si la respuesta está bien fundamentada (eso se revisa en las pruebas) |
| **n8n** (`workflow.json`) | Recibe la consulta por Webhook; lee y extrae el texto de `knowledge_base.md`; incluye el documento completo en el prompt; llama a Gemini; convierte la salida del modelo en el objeto del contrato; responde al Webhook | No guarda estado entre ejecuciones ni decide reintentos. No inventa respuestas si el modelo falla |
| **Gemini** (`gemini-3.5-flash-lite`) | Elige la categoría principal; decide `resolved` o `needs_review` aplicando la política; redacta `answer` o `reason`; indica las fuentes usadas | No accede a nada fuera del prompt. No decide el estado `error`, que es técnico y lo registra Python |

## Decisiones

Cada decisión indica la alternativa considerada y por qué se eligió. Las que dicen **[A decidir]** se cierran en equipo y se registran en la bitácora con fecha.

### 1. Estado

**Decisión.** El estado es un diccionario indexado por identificador, guardado en `data/state.json`:

```json
{
  "consulta_001": {
    "id": "consulta_001",
    "category": "cursos",
    "status": "resolved",
    "answer": "...",
    "reason": null,
    "sources": ["cursos"]
  },
  "consulta_013": {
    "id": "consulta_013",
    "status": "error",
    "reason": "No se pudo conectar con el Webhook: ...",
    "attempts": 1
  }
}
```

- Las consultas `resolved` y `needs_review` son finales: no se reenvían.
- Las consultas `error` se reintentan en la próxima ejecución.
- Una consulta nueva (id que no está en el diccionario) se procesa sin tocar las finalizadas.

**Alternativas consideradas.**

| Alternativa | Por qué no |
|---|---|
| Una lista de resultados en lugar de un diccionario | Buscar si un id ya fue procesado obliga a recorrer la lista; la especificación pide un diccionario por identificador |
| Un archivo de resultado por consulta | Más archivos para revisar y para mantener consistentes; la especificación pide un único JSON |
| Mover los `.txt` procesados a otra carpeta | Cambia el inbox de entrada y complica repetir las 12 consultas para la comparación antes/después |

**[A decidir]** Campos extra en el registro de `error` (por ejemplo `attempts` y la fecha del último intento). Sirven para la bitácora y para el límite de reintentos, pero no forman parte del contrato de n8n.

### 2. Clasificación

**Decisión.** La categoría indica el **tema principal** de la consulta. Valores permitidos: `institucion`, `cursos`, `inscripciones`, `horarios`, `calendario`, `certificaciones`, `fuera_de_alcance`.

Criterios que se le dan al modelo en el prompt:

- `horarios`: días y horas de cursada (por ejemplo, "martes y jueves de 19:00 a 21:00"). Se respalda con la fuente `calendario`, porque no hay una fuente llamada `horarios`.
- `calendario`: fechas de inicio y períodos de inscripción.
- `fuera_de_alcance`: temas que la institución no atiende (servicios bancarios, asesoramiento migratorio) o que no tienen relación con la base.
- **Consultas con varios temas** (propuesta): si la consulta se deriva, la categoría es la del tema que provoca la derivación; si se resuelve, la del tema de la primera pregunta. **[A decidir]** confirmarlo después de ver la línea de base.

**Alternativa considerada.** Clasificar en Python con palabras clave antes de enviar. Se descarta porque duplica la decisión, falla con sinónimos y la consigna asigna la clasificación al workflow.

### 3. Fundamentación

**Decisión.**

- n8n incluye el **documento completo** en el prompt, no fragmentos. La base es corta (cinco secciones) y entra entera en el contexto; RAG y embeddings están fuera del alcance.
- El prompt le exige al modelo usar solo hechos explícitos del documento y citar en `sources` las secciones que respaldan cada afirmación (`institucion`, `cursos`, `inscripciones`, `calendario`, `certificaciones`).
- El prompt incluye la política de estados de la especificación, con el matiz de que **"no hay información publicada" no equivale a "no existe"**: si se pregunta por una disponibilidad futura sin datos, se deriva.
- **[A decidir]** Configuración del nodo de Gemini: temperatura baja (0 o cercana) para respuestas estables entre corridas, y salida en formato JSON si el nodo lo permite.

**Cómo se aplica la política a los casos que pide la Tarea 0** (clasificación esperada propuesta para las consultas públicas; el registro formal de esperados va en `docs/pruebas.md` antes de ejecutar):

| Caso | Tratamiento | Ejemplos del inbox |
|---|---|---|
| Se puede responder con la documentación | `resolved`, `answer` con los hechos, `reason: null`, al menos una fuente | `consulta_001` (no requiere saber programar → `cursos`), `consulta_004` (es gratuito → `cursos`), `consulta_006` (correo de atención → `institucion`) |
| Ambigua o sin información suficiente | `needs_review`, `answer: null`, `reason` explica qué falta, fuentes que justifican la derivación | `consulta_012` ("¿Cuánto dura el curso?": no dice cuál, hay tres con duraciones distintas), `consulta_011` (presenciales en enero de 2027: no hay fechas anunciadas, no se puede afirmar que no habrá) |
| Varias preguntas, solo algunas con respuesta | Se deriva la consulta completa (`needs_review`) y `reason` explica qué parte no se puede responder | `consulta_009` (con 17 años sí puede inscribirse, pero los presenciales de enero no tienen información), `consulta_010` (cómo inscribirse sí, pago en cuotas no tiene información publicada) |
| Varias preguntas, todas con respuesta | `resolved`, responde todas las partes y cita todas las fuentes usadas | `consulta_007` (`inscripciones` + `calendario`), `consulta_008` (`cursos` + `certificaciones`) |
| Fallo técnico | No lo decide el modelo: Python registra `error` con el id, un motivo comprensible y conserva los demás resultados | Webhook caído, n8n devuelve HTTP 500, JSON inválido, respuesta que incumple el contrato |

**Alternativa considerada.** Dejar que el modelo use conocimiento general cuando la base no alcanza. Se descarta: produce datos inventados y la rúbrica evalúa hechos respaldados por la base.

### 4. Contrato entre componentes y validación

**Decisión.**

- n8n **sobrescribe el `id`** con el que llegó en el Webhook, en lugar de confiar en que el modelo lo copie bien. Python igual verifica que coincida.
- n8n interpreta la salida del modelo (quitando, si aparecen, las marcas de bloque de código) antes de responder. **[A decidir]** Si el modelo devuelve algo que no es JSON, n8n responde con un código HTTP de error para que Python lo registre como `error`, en vez de inventar un resultado.
- Python valida, en este orden: que sea un objeto con exactamente los seis campos; tipos; `category` y `status` dentro de los valores permitidos; `id` igual al enviado; `sources` como lista sin duplicados y con fuentes válidas; coherencia (`resolved` → `answer` no vacío, `reason` null, al menos una fuente; `needs_review` → `answer` null, `reason` no vacío).
- Una respuesta que incumple el contrato se guarda como `error` con el motivo concreto (por ejemplo "status=resolved sin fuentes"), no como resultado.

**Alternativa considerada.** Validar solo en n8n. Se descarta como única defensa: la consigna pide la validación en Python, y validar en los dos lados permite saber dónde se originó el problema.

### 5. Persistencia

**Decisión.**

- Si `data/state.json` no existe, se empieza con un diccionario vacío.
- Si existe pero no es JSON válido o no es un diccionario, el programa **se detiene con un mensaje visible** y no toca el archivo. No se sobrescribe ni se "repara" en silencio.
- El estado se guarda **después de cada consulta**, para que un corte a mitad de la ejecución no pierda los resultados anteriores.
- **[A decidir]** Escritura segura: escribir primero en un archivo temporal y reemplazar con `os.replace`, para que un corte durante la escritura no deje el JSON a medias.
- El archivo de estado es local y no se publica en la entrega. Los resultados relevantes se copian a `docs/pruebas.md`.

**Alternativa considerada.** Guardar todo al final de la ejecución. Es más simple, pero un fallo a mitad pierde lo ya procesado.

### 6. Errores

| Situación | Dónde se detecta | Tratamiento |
|---|---|---|
| Inbox vacío o sin `.txt` | Python | Termina sin enviar solicitudes e informa que no había consultas |
| Consulta vacía | Python | `error` ("consulta vacía"), sin llamar a n8n |
| n8n caído, puerto cerrado, tiempo de espera | `call_n8n` (`WebhookError`) | `error` con el motivo del mensaje; sigue con la siguiente consulta |
| HTTP de error (por ejemplo 404 por URL de prueba, 500 por fallo del workflow) | `call_n8n` | `error` con el código HTTP |
| Respuesta que no es JSON o no es un objeto | `call_n8n` | `error` ("JSON inválido") |
| JSON que incumple el contrato | Validación de Python | `error` con el campo o la regla que falló |
| Archivo de estado corrupto | Python, al iniciar | Se detiene antes de enviar nada, con mensaje claro; el archivo queda intacto |
| Configuración ausente o incompleta | Python, al iniciar | Se detiene con un mensaje que indica qué falta |

**Reintentos.** Las consultas en `error` se reintentan **una vez por ejecución**, nunca en un ciclo sin fin. **[A decidir]** Si además hay un tope total (por ejemplo, tres intentos acumulados) y qué pasa al superarlo.

**Tiempos.** n8n corta cada ejecución a los 60 segundos (`EXECUTIONS_TIMEOUT` en `compose.yaml`) y `call_n8n` espera hasta 90, así que un workflow lento llega a Python como error HTTP y no como espera infinita.

**Cuota de Gemini.** La capa gratuita tiene límites por minuto. **[A decidir]** Si se agrega una pausa corta entre consultas para no recibir errores de cuota al enviar las 12 seguidas. Un error de cuota queda como `error` y se reintenta en la siguiente ejecución.

### 7. Decisiones del workflow y del prompt

**[A completar por el bloque del workflow]** cuando el workflow esté armado (Tarea 3). Incluir:

- Nodos usados y en qué orden (Webhook → lectura del archivo → extracción de texto → Gemini → interpretación del JSON → Respond to Webhook).
- Estructura del prompt: rol, política de estados, criterios de categoría, documento completo, consulta, formato de salida.
- Qué se probó con una sola consulta antes de conectar todo el inbox.
- Por qué se usa la URL de producción y no la de prueba.

### 8. Mejora evaluada

**[A completar]** en la Tarea 5: qué problema de la línea de base motivó el cambio, qué se modificó (código, workflow o prompt), resultado antes/después con las 12 consultas y si se conservó o se descartó. El detalle va en `docs/pruebas.md`; aquí se resume la decisión.

## Uso responsable de IA

Esta sección sigue los criterios de IA Responsable del curso: aplicar equidad, justicia y transparencia a aspectos concretos de esta solución, con evidencia del desarrollo y de las pruebas. Las respuestas generales sin relación con el proyecto no suman. Cuando haga falta, se remite a `docs/pruebas.md` o a `docs/bitacora.md` sin copiar su contenido.

El análisis en desarrollo está en `docs/ia_responsable.md` (borrador del 2/12); cuando se cierre, se resume en esta sección.

Cada bloque redacta el aspecto más cercano a su trabajo. El aspecto Datos y el análisis final se cierran entre las tres en la Tarea 5 (12 de diciembre), cuando ya hay resultados de pruebas.

### Datos

**[A completar entre las tres]**

- La documentación (`knowledge_base.md`) se usa como **contexto** para Gemini: no se entrena el modelo.
- Qué documentación y qué consultas usa el sistema (12 consultas sintéticas del inbox y casos propios).
- Qué información falta o es ambigua en la base (ejemplos concretos, con la sección).
- Qué sesgos, vacíos o limitaciones podrían afectar las respuestas.
- Cómo reconoce el sistema que no tiene información suficiente (`needs_review` con `reason`; ver decisión 3).

### Herramientas y procesos

**[A completar por el bloque del workflow]**

- Tecnologías, modelo (`gemini-3.5-flash-lite`) y fuentes usadas.
- Decisiones relevantes del desarrollo y por qué (remitir a las decisiones 1 a 8).
- Cómo se verificaron las respuestas del sistema y el material generado con IA durante el desarrollo.
- Qué evidencias explican los cambios (versiones del prompt, entradas de la bitácora).

### Seguridad y privacidad

**[A completar por el bloque del procesador]**

- Qué se envía a Gemini (la consulta y la base completa) y qué se guarda localmente (`data/state.json`).
- Cómo se protegen las claves: la clave vive solo en la credencial de n8n; no va en código, prompt, configuración, capturas ni en `workflow.json`.
- Cómo se verifica que archivos, capturas y entrega no expongan información sensible (revisión antes de entregar).
- Qué riesgos adicionales aparecerían con datos reales (datos personales de estudiantes enviados a un servicio externo, conservación del estado, consentimiento).

### Funcionalidades y limitaciones

**[A completar por el bloque de pruebas]**

- Qué puede hacer el sistema y qué queda fuera de su alcance (ver Límites).
- Cómo comunica que una consulta necesita revisión humana.
- Qué pasa ante consultas ambiguas, incompletas o escritas de formas diferentes (con casos de `docs/pruebas.md`).
- Cómo se le comunicarían las limitaciones a una persona que usara la herramienta.

### Análisis de riesgos y propuestas de mejora

**[A completar entre las tres en la Tarea 5]** Cada fila tiene que apoyarse en una prueba, una decisión o la documentación técnica, y distinguir lo implementado de lo pendiente.

| Riesgo o limitación concreta | Consecuencia y a quién afecta | Evidencia | Medida | Estado |
|---|---|---|---|---|
| [Ejemplo: Gemini responde con un dato que no está en la base] | [Una persona recibe información falsa sobre inscripciones] | [Caso N de `pruebas.md`] | [Regla en el prompt y validación de fuentes en Python] | Implementada / Pendiente |

## Organización del trabajo

El trabajo se divide en tres bloques de carga pareja (unas 28 horas cada uno). Qué integrante toma cada bloque se define en equipo y se registra en `docs/bitacora.md`.

| Bloque | Actividades | Artefactos | Responsable | Revisa |
|---|---|---|---|---|
| A · Procesador Python | Lectura de configuración e inbox, diccionario de estados, validación del contrato, errores y reintentos | `processor.py`, `config.example.json`, secciones 1, 4 (Python), 5 y 6 de este documento | [A completar] | Bloque C |
| B · Workflow n8n y Gemini | Webhook, lectura de la base, prompt, interpretación del JSON, publicación y exportación | `workflow.json`, secciones 2, 3, 4 (n8n) y 7 de este documento | [A completar] | Bloque A |
| C · Pruebas y documentación | Esperados previos, casos propios, comprobaciones técnicas, comparación antes/después, README y presentación | `docs/pruebas.md`, `presentacion/README.md`, sección 8 de este documento | [A completar] | Bloque B |

**En conjunto:** problema, alcance, recorrido y responsabilidades (primeras dos secciones de este documento); elección de la mejora; ensayo de la defensa. Cada integrante debe poder explicar cualquier parte del diseño.

**Revisión:** cada bloque revisa el trabajo de otro antes de integrarlo (pull request o revisión acordada). Las decisiones marcadas **[A decidir]** se cierran en una reunión y se anotan en la bitácora con fecha y motivo.

**Uso de IA en este documento:** este borrador se redactó con ayuda de IA a partir de la consigna, la especificación técnica, la base de conocimiento y el plan del equipo. El equipo debe verificarlo contra esas fuentes, corregir lo que no comparta y registrar en la bitácora qué se conservó, qué se cambió y por qué.

## Historial de cambios

| Fecha | Versión | Cambio | Quién |
|---|---|---|---|
| 01/12/2026 | v1 borrador | Primera versión a partir de la plantilla | [A completar] |
| 02/12/2026 | v1 borrador | Se agrega la sección Uso responsable de IA según los criterios del curso | [A completar] |
