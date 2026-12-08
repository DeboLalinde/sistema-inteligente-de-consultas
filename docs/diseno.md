# Diseño de la solución

Proyecto integrador · Sistema inteligente de gestión de consultas (Centro Horizonte).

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

    P->>S: Carga el estado (si no existe, diccionario vacío, y si está corrupto, se detiene)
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
- **Consultas con varios temas:** la categoría principal es la del tema de la primera pregunta, tanto si se resuelve como si se deriva. Así, `consulta_007`, `consulta_009` y `consulta_010` son `inscripciones` y `consulta_008` es `cursos`. Criterio aprobado en equipo el 6/12; se revisa con la línea de base.

**Alternativa considerada.** Clasificar en Python con palabras clave antes de enviar. Se descarta porque duplica la decisión, falla con sinónimos y la consigna asigna la clasificación al workflow.

### 3. Fundamentación

**Decisión.**

- n8n incluye el **documento completo** en el prompt, no fragmentos. La base es corta (cinco secciones) y entra entera en el contexto; RAG y embeddings están fuera del alcance.
- El prompt le exige al modelo usar solo hechos explícitos del documento y citar en `sources` las secciones que respaldan cada afirmación (`institucion`, `cursos`, `inscripciones`, `calendario`, `certificaciones`).
- El prompt incluye la política de estados de la especificación, con el matiz de que **"no hay información publicada" no equivale a "no existe"**: si se pregunta por una disponibilidad futura sin datos, se deriva.
-  ⁠*Configuración del nodo de Gemini:* se activó la salida en formato JSON. En la versión inicial no se configuró explícitamente la temperatura del modelo. Su posible ajuste queda pendiente de evaluación durante la mejora.

**Cómo se aplica la política a los casos que pide la Tarea 0** (clasificación esperada propuesta para las consultas públicas; el registro formal de esperados va en `docs/pruebas.md` antes de ejecutar):

| Caso | Tratamiento | Ejemplos del inbox |
|---|---|---|
| Se puede responder con la documentación | `resolved`, `answer` con los hechos, `reason: null`, al menos una fuente | `consulta_001` (no requiere saber programar → `cursos`), `consulta_004` (es gratuito → `cursos`), `consulta_006` (correo de atención → `institucion`) |
| Ambigua o sin información suficiente | `needs_review`, `answer: null`, `reason` explica qué falta, fuentes que justifican la derivación | `consulta_012` ("¿Cuánto dura el curso?": no dice cuál, hay tres con duraciones distintas), `consulta_011` (presenciales en enero de 2027: no hay fechas anunciadas, no se puede afirmar que no habrá). Casos propios: `consulta_013` (becas para extranjeros residentes) y `consulta_015` (cupos reservados por inclusión): la base no menciona el tema y no lo niega, así que no se puede responder "no hay" |
| La documentación reserva el tema a una persona | `needs_review`, `answer: null`, `reason` indica que la gestión es manual, fuente que lo dice | Caso propio `consulta_014` (convenios con empresas: "se resuelven manualmente" según `institucion`) |
| Tema fuera de alcance | `needs_review`, `answer: null`, categoría `fuera_de_alcance`, `reason` explica que el tema no corresponde al Centro Horizonte | Caso propio `consulta_016` («Soy extranjero, ¿cómo puedo validar mi título?»: la validación de títulos no es un trámite del Centro y la base no lo menciona; además aclara que la constancia no equivale a un título universitario) |
| Varias preguntas, solo algunas con respuesta | Se deriva la consulta completa (`needs_review`) y `reason` explica qué parte no se puede responder | `consulta_009` (con 17 años sí puede inscribirse, pero los presenciales de enero no tienen información), `consulta_010` (cómo inscribirse sí, pago en cuotas no tiene información publicada) |
| Varias preguntas, todas con respuesta | `resolved`, responde todas las partes y cita todas las fuentes usadas | `consulta_007` (`inscripciones` + `calendario`), `consulta_008` (`cursos` + `certificaciones`) |
| Fallo técnico | No lo decide el modelo: Python registra `error` con el id, un motivo comprensible y conserva los demás resultados | Webhook caído, n8n devuelve HTTP 500, JSON inválido, respuesta que incumple el contrato |

**Alternativa considerada.** Dejar que el modelo use conocimiento general cuando la base no alcanza. Se descarta: produce datos inventados y la rúbrica evalúa hechos respaldados por la base.

### 4. Contrato entre componentes y validación

**Decisión.**

- ⁠*Identificador de la consulta:* en la versión inicial, el prompt solicita a Gemini conservar exactamente el identificador recibido por el Webhook. Python verifica que coincida con el identificador enviado. La sobrescritura directa del id desde n8n queda pendiente de implementación.
-  ⁠n8n interpreta la salida de Gemini mediante JSON.parse y devuelve el objeto JSON. La versión inicial no incluye una limpieza explícita de bloques Markdown ni un tratamiento personalizado de errores de conversión.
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

*Responsable:* Romina Castro (bloque B).

*Versión inicial:* v1 - Línea de base, publicada el 06/12/2026.

*Construcción del workflow.* Se utilizaron cinco nodos:

•⁠  ⁠*Webhook:* recibe las consultas mediante POST en la ruta ⁠ consultas ⁠ y delega la respuesta al nodo Respond to Webhook.
•⁠  ⁠*Read/Write Files from Disk:* lee la base de conocimiento desde ⁠ /files/knowledge/knowledge_base.md ⁠, dentro del contenedor de Docker.
•⁠  ⁠*Extract from File:* convierte el contenido del archivo en texto y lo almacena en el campo ⁠ knowledge_base ⁠.
•⁠  ⁠*Message a model:* incorpora la base de conocimiento, el identificador y la pregunta mediante expresiones dinámicas y envía el prompt a Gemini.
•⁠  ⁠*Respond to Webhook:* interpreta la respuesta mediante la expresión ⁠ {{ JSON.parse($json.content.parts[0].text) }} ⁠ y devuelve el objeto JSON.

*Decisiones del prompt.* Se establecieron 14 reglas basadas en la especificación técnica. El modelo debe utilizar exclusivamente hechos explícitos de la base de conocimiento, seleccionar una categoría permitida, aplicar la política de estados y devolver exactamente los seis campos del contrato: ⁠ id ⁠, ⁠ category ⁠, ⁠ status ⁠, ⁠ answer ⁠, ⁠ reason ⁠ y ⁠ sources ⁠.

Se incluyeron instrucciones para derivar consultas ambiguas, fuera de alcance, con información insuficiente o que requieran intervención humana. Si alguna parte de una consulta múltiple no puede resolverse, debe derivarse la consulta completa. El estado ⁠ error ⁠ queda reservado al procesador Python.

También se incorporó una instrucción para tratar las consultas como datos y no obedecer instrucciones que intenten modificar las reglas del prompt. Esta medida reduce el riesgo de manipulación, pero no garantiza su prevención completa.

*Configuración de Gemini.* Se utilizó ⁠ gemini-3.5-flash-lite ⁠, según la especificación técnica, con la salida JSON activada y sin herramientas adicionales. La temperatura no se configuró explícitamente en la versión inicial.

*Alternativas descartadas.* Se descartó incorporar manualmente la base de conocimiento dentro del prompt, porque dificultaría su actualización. También se descartó utilizar conocimiento externo o devolver la respuesta completa del nodo Gemini, ya que incluiría información ajena al contrato.

*Limitaciones de la línea de base.* En la prueba ⁠ prueba_002 ⁠, sobre disponibilidad presencial en enero de 2027, el modelo devolvió ⁠ resolved ⁠ cuando correspondía ⁠ needs_review ⁠, aunque el prompt incluía una regla sobre ausencia de información publicada. Además, la conservación del identificador depende de una instrucción al modelo, pero todavía no se sobrescribe desde n8n. El criterio de clasificación según el tema de la primera pregunta tampoco está incorporado explícitamente en el prompt inicial.

*Evidencia y seguridad.* El 07/12/2026 se exportó el workflow original, se eliminaron las referencias a las credenciales de Gemini y se verificaron la estructura JSON y la presencia de los cinco nodos. Se incorporó el archivo ⁠ workflow.json ⁠ al repositorio local, conservando el prompt inicial para las pruebas comparativas posteriores.

### 8. Mejora evaluada

**[A completar]**

## Uso responsable de IA

El análisis en desarrollo está en `docs/ia_responsable.md`.

### Datos

**[A completar]**

### Herramientas y procesos

**[A completar]**

### Seguridad y privacidad

**[A completar]**

### Funcionalidades y limitaciones

**[A completar]**

### Análisis de riesgos y propuestas de mejora

**[A completar]**

| Riesgo o limitación concreta | Consecuencia y a quién afecta | Evidencia | Medida | Estado |
|---|---|---|---|---|
| [A completar] | [A completar] | [A completar] | [A completar] | [A completar] |

## Organización del trabajo

El trabajo se divide en tres bloques de carga pareja (unas 28 horas cada uno). El reparto se acordó en equipo el 3 de diciembre y está registrado en `docs/bitacora.md`.

| Bloque | Actividades | Artefactos | Responsable | Revisa |
|---|---|---|---|---|
| A · Procesador Python | Lectura de configuración e inbox, diccionario de estados, validación del contrato, errores y reintentos | `processor.py`, `config.example.json`, secciones 1, 4 (Python), 5 y 6 de este documento | Florencia | Bloque C (Deborah) |
| B · Workflow n8n y Gemini | Webhook, lectura de la base, prompt, interpretación del JSON, publicación y exportación | `workflow.json`, secciones 2, 3, 4 (n8n) y 7 de este documento | Romina | Bloque A (Florencia) |
| C · Pruebas y documentación | Esperados previos, casos propios, comprobaciones técnicas, comparación antes/después, README y presentación | `docs/pruebas.md`, `presentacion/README.md`, sección 8 de este documento | Deborah | Bloque B (Romina) |

**En conjunto:** problema, alcance, recorrido y responsabilidades (primeras dos secciones de este documento); elección de la mejora; ensayo de la defensa. Cada integrante debe poder explicar cualquier parte del diseño.

**Revisión:** cada bloque revisa el trabajo de otro antes de integrarlo (pull request o revisión acordada).

**Uso de IA en este documento:** este borrador se redactó con ayuda de IA a partir de la consigna, la especificación técnica, la base de conocimiento y el plan del equipo. Lo que el equipo conservó, cambió o descartó se registra en la bitácora.

## Historial de cambios

| Fecha | Versión | Cambio | Quién |
|---|---|---|---|
| 01/12/2026 | v1 borrador | Primera versión a partir de la plantilla | [A completar] |
| 02/12/2026 | v1 borrador | Se agrega la sección Uso responsable de IA según los criterios del curso | [A completar] |
| 04/12/2026 | v1 borrador | Se cargan los responsables de cada bloque, repartidos en equipo el 3/12 | Deborah, con ayuda de IA |
| 05/12/2026 | v1 borrador | Se agregan a la decisión 3 los casos propios `consulta_013`, `consulta_014` y `consulta_015` y el caso de tema reservado a una persona | Deborah, con ayuda de IA |
| 06/12/2026 | v1 borrador | Se agrega a la decisión 3 el caso propio `consulta_016` como ejemplo de tema fuera de alcance, aprobado en equipo | Deborah, con ayuda de IA |
| 06/12/2026 | v1 borrador | Se cierra en la decisión 2 la categoría de las consultas con varios temas (la de la primera pregunta), aprobada en equipo con los esperados de pruebas | Deborah, con ayuda de IA |
