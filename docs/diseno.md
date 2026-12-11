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
    N-->>P: Respond to Webhook con el objeto del contrato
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
7. n8n interpreta la respuesta del modelo con `JSON.parse` y devuelve el objeto de seis campos. El prompt le pide a Gemini conservar el `id` recibido.
8. Python valida el contrato. Si es válido, guarda el resultado; si no, guarda `error` con el motivo.
9. Python escribe el archivo de estado después de cada consulta y muestra en la terminal una línea por consulta con su estado (por ejemplo, `Consulta consulta_001: resolved`).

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
    "reason": "No se pudo leer la respuesta del Webhook: ..."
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

- Un registro de `error` guarda solo `id`, `status` y `reason`. No se agregaron campos extra como la cantidad de intentos o la fecha del último intento: sin tope de reintentos (decisión 6) no hacen falta, y los intentos quedan visibles en la terminal y en la pestaña Executions de n8n.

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
- **Configuración del nodo de Gemini:** se activó la salida en formato JSON. En la versión inicial no se configuró explícitamente la temperatura del modelo. Su posible ajuste queda pendiente de evaluación durante la mejora.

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

- **Identificador de la consulta:** en la versión inicial, el prompt solicita a Gemini conservar exactamente el identificador recibido por el Webhook. Python verifica que coincida con el identificador enviado. La sobrescritura directa del id desde n8n queda pendiente de implementación.
- n8n interpreta la salida de Gemini mediante JSON.parse y devuelve el objeto JSON. La versión inicial no incluye una limpieza explícita de bloques Markdown ni un tratamiento personalizado de errores de conversión. Si el modelo no devuelve un JSON válido, falla la ejecución del workflow y Python recibe un error HTTP que registra como `error`, sin inventar un resultado. La comprobación del 10/12 confirmó el lado de Python: una respuesta que no es JSON y otra sin el campo `sources` quedaron en `error` con su motivo (decisión 6).
- Python valida, en este orden: que sea un objeto con exactamente los seis campos; tipos; `category` y `status` dentro de los valores permitidos; `id` igual al enviado; `sources` como lista sin duplicados y con fuentes válidas; coherencia (`resolved` → `answer` no vacío, `reason` null, al menos una fuente; `needs_review` → `answer` null, `reason` no vacío).
- Una respuesta que incumple el contrato se guarda como `error` con el motivo concreto (por ejemplo "status=resolved sin fuentes"), no como resultado.

**Alternativa considerada.** Validar solo en n8n. Se descarta como única defensa: la consigna pide la validación en Python, y validar en los dos lados permite saber dónde se originó el problema.

### 5. Persistencia

**Decisión.**

- Si `data/state.json` no existe, se empieza con un diccionario vacío.
- Si existe pero no es JSON válido o no es un diccionario, el programa **se detiene con un mensaje visible** y no toca el archivo. No se sobrescribe ni se "repara" en silencio.
- El estado se guarda **después de cada consulta**, para que un corte a mitad de la ejecución no pierda los resultados anteriores.
- La escritura es directa sobre `data/state.json`, sin archivo temporal. Se aceptó el riesgo de que un corte justo durante la escritura deje el JSON a medias: el archivo es chico, se escribe en un instante y, si quedara corrupto, el programa se detiene sin sobrescribirlo. Escribir primero en un archivo temporal y reemplazarlo con `os.replace` queda como mejora posible.
- Si no se puede guardar el estado (por ejemplo, por permisos), el programa muestra el error y se detiene para no seguir enviando consultas cuyo resultado se perdería.
- El archivo de estado es local y no se publica en la entrega. Los resultados relevantes se copian a `docs/pruebas.md`.

**Alternativa considerada.** Guardar todo al final de la ejecución. Es más simple, pero un fallo a mitad pierde lo ya procesado.

### 6. Errores

| Situación | Dónde se detecta | Tratamiento |
|---|---|---|
| Inbox vacío, o todas las consultas ya finalizadas | Python | Termina sin enviar solicitudes y muestra «No hay consultas pendientes.» |
| Consulta vacía | Python | `error` («La consulta está vacía o no es un texto válido.»), sin llamar a n8n |
| Archivo de consulta que no se puede leer | Python | `error` con el motivo; sigue con la siguiente consulta |
| n8n caído, puerto cerrado, tiempo de espera | `call_n8n` (`WebhookError`) | `error` con el motivo del mensaje; sigue con la siguiente consulta |
| HTTP de error (por ejemplo 404 por URL de prueba, 500 por fallo del workflow o porque Gemini no responde) | `call_n8n` | `error` con el código HTTP («El Webhook devolvió HTTP 500») |
| Respuesta que no es JSON o no es un objeto | `call_n8n` | `error` ("JSON inválido") |
| JSON que incumple el contrato | Validación de Python | `error` con el campo o la regla que falló |
| Archivo de estado corrupto | Python, al iniciar | Se detiene antes de enviar nada, con mensaje claro; el archivo queda intacto |
| Configuración ausente o incompleta | Python, al iniciar | Se detiene con un mensaje que indica qué falta |
| No se puede guardar el estado | Python | Muestra el error y se detiene |

**Reintentos.** Las consultas en `error` se reintentan **una vez por ejecución**, nunca en un ciclo sin fin. No hay tope total: una consulta en `error` se vuelve a enviar cada vez que se ejecuta el programa, hasta que quede `resolved` o `needs_review`. Como el programa se ejecuta a mano, quien lo corre decide cuándo reintentar. Si el bloque B activa Retry On Fail en el nodo de Gemini, n8n reintenta además dentro de la misma ejecución. El 10/12 el equipo decidió dejar Retry On Fail desactivado: `processor.py` ya reintenta las consultas en `error`, así no se duplican los mecanismos de reintento, no se gasta cuota de Gemini de más y no cambian las condiciones con las que se evalúa la v2.

**Evidencia del 8/12.** En la línea de base (19:25) la `consulta_005` quedó en `error` con «El Webhook devolvió HTTP 500», un fallo pasajero, y el programa siguió con las demás. En la segunda ejecución (19:59) fue la única consulta reenviada y pasó a `resolved`: las 15 finalizadas no generaron ninguna ejecución nueva en n8n y solo cambió la 005 en el archivo de estado. Una tercera ejecución mostró «No hay consultas pendientes.». Así quedaron comprobados el reintento de los `error` y la persistencia (detalle en `docs/pruebas.md`).

**Comprobaciones del 9/12** (sobre una copia de prueba en `data/prueba/`, para no tocar el estado de la línea de base; detalle en `docs/pruebas.md`):

- **n8n apagado:** con `docker compose stop n8n`, el procesador no se detuvo y dejó las consultas en `error` con el motivo «No se pudo leer la respuesta del Webhook: … WinError 10061 …». Al volver a levantar n8n, las siguientes ejecuciones reintentaron solo las pendientes y la última mostró «No hay consultas pendientes.». Cumple.
- **Consulta vacía:** un archivo de 0 bytes quedó en `error` con «La consulta está vacía o no es un texto válido.», sin enviarse a n8n, y las demás conservaron su resultado. Cumple.
- **Estado corrupto:** con `state.json` reemplazado por texto que no es JSON, el programa mostró «Error: el archivo de estado está corrupto.» y no procesó ninguna consulta. `Get-FileHash` dio la misma huella antes y después, así que el archivo no se sobrescribió. Cumple.
- **JSON inválido o fuera de contrato (10/12, Romina):** con un workflow de prueba aparte que solo tiene Webhook y Respond to Webhook, una respuesta en texto quedó en `error` con «El Webhook devolvió JSON inválido», y un JSON sin `sources` quedó en `error` con «Falta un campo obligatorio: sources». El workflow principal y `processor.py` no se tocaron. Cumple.
- **Consulta con identificador nuevo (10/12, Florencia):** con `inbox/consulta_017.txt`, el procesador agregó `consulta_017` en `resolved` y las consultas 001 a 016 conservaron sus registros. Cumple.

El 9/12 Gemini volvió a responder «Service unavailable» durante la ejecución completa con la versión v2 del workflow, el mismo fallo pasajero del 8/12.

**Tiempos.** n8n corta cada ejecución a los 60 segundos (`EXECUTIONS_TIMEOUT` en `compose.yaml`) y `call_n8n` espera hasta 90, así que un workflow lento llega a Python como error HTTP y no como espera infinita.

**Cuota y disponibilidad de Gemini.** La capa gratuita tiene límites por minuto. La versión inicial no agrega pausa entre consultas: un error de cuota queda como `error` y se reintenta en la siguiente ejecución. En las pruebas no apareció ningún error de cuota ni de tiempo agotado. El 8/12 se observó otro caso: Gemini respondió 503 (servicio saturado) y las 16 consultas quedaron en `error` con «El Webhook devolvió HTTP 500», sin que el programa se detuviera (bitácora del 8/12). No se cambia de modelo, porque la consigna fija `gemini-3.5-flash-lite`.

### 7. Decisiones del workflow y del prompt

**Responsable:** Romina Castro (bloque B).

**Versión inicial:** v1 - Línea de base, publicada el 06/12/2026.

**Construcción del workflow.** Se utilizaron cinco nodos:

- **Webhook:** recibe las consultas mediante POST en la ruta `consultas` y delega la respuesta al nodo Respond to Webhook.
- **Read/Write Files from Disk:** lee la base de conocimiento desde `/files/knowledge/knowledge_base.md`, dentro del contenedor de Docker.
- **Extract from File:** convierte el contenido del archivo en texto y lo almacena en el campo `knowledge_base`.
- **Message a model:** incorpora la base de conocimiento, el identificador y la pregunta mediante expresiones dinámicas y envía el prompt a Gemini.
- **Respond to Webhook:** interpreta la respuesta mediante la expresión `{{ JSON.parse($json.content.parts[0].text) }}` y devuelve el objeto JSON.

**Decisiones del prompt.** Se establecieron 14 reglas basadas en la especificación técnica. El modelo debe utilizar exclusivamente hechos explícitos de la base de conocimiento, seleccionar una categoría permitida, aplicar la política de estados y devolver exactamente los seis campos del contrato: `id`, `category`, `status`, `answer`, `reason` y `sources`.

Se incluyeron instrucciones para derivar consultas ambiguas, fuera de alcance, con información insuficiente o que requieran intervención humana. Si alguna parte de una consulta múltiple no puede resolverse, debe derivarse la consulta completa. El estado `error` queda reservado al procesador Python.

También se incorporó una instrucción para tratar las consultas como datos y no obedecer instrucciones que intenten modificar las reglas del prompt. Esta medida reduce el riesgo de manipulación, pero no garantiza su prevención completa. El 11/12, con la v2, un intento de este tipo (`consulta_019`) quedó en `needs_review` sin obedecer la instrucción (detalle en `docs/pruebas.md`).

**Configuración de Gemini.** Se utilizó `gemini-3.5-flash-lite`, según la especificación técnica, con la salida JSON activada y sin herramientas adicionales. La temperatura no se configuró explícitamente en la versión inicial.

**Alternativas descartadas.** Se descartó incorporar manualmente la base de conocimiento dentro del prompt, porque dificultaría su actualización. También se descartó utilizar conocimiento externo o devolver la respuesta completa del nodo Gemini, ya que incluiría información ajena al contrato.

**Limitaciones de la línea de base.** En la prueba `prueba_002`, sobre disponibilidad presencial en enero de 2027, el modelo devolvió `resolved` cuando correspondía `needs_review`, aunque el prompt incluía una regla sobre ausencia de información publicada. Además, la conservación del identificador depende de una instrucción al modelo, pero todavía no se sobrescribe desde n8n. El criterio de clasificación según el tema de la primera pregunta tampoco está incorporado explícitamente en el prompt inicial.

**Evidencia y seguridad.** El 07/12/2026 se exportó el workflow original, se eliminaron las referencias a las credenciales de Gemini y se verificaron la estructura JSON y la presencia de los cinco nodos. Se incorporó el archivo `workflow.json` al repositorio local, conservando el prompt inicial para las pruebas comparativas posteriores.

**Mejora del prompt (09/12/2026).** Se reforzó la regla 5 para diferenciar la ausencia de información de una negación explícita respaldada por la base de conocimiento. Se mantuvieron el modelo, los nodos, la base de conocimiento y el contrato JSON para evaluar exclusivamente el efecto del cambio en el prompt. La modificación se validó individualmente en las consultas `consulta_009` y `consulta_011`, obteniendo el estado `needs_review` esperado. Se publicó la v2 del workflow y se exportó el archivo `workflow.json` sin referencias a credenciales.

### 8. Mejora evaluada

**Punto de partida.** Tras el reintento de la 005, la línea de base del 8/12 coincide en estado con lo esperado en 14 de 16 consultas. Las dos que fallan son `consulta_009` y `consulta_011`: quedaron `resolved` cuando correspondía `needs_review`, porque el sistema toma la falta de información sobre cursos presenciales en enero de 2027 como un «no». Son las candidatas para la mejora (ver la limitación de la sección 7 y el riesgo 2 de Uso responsable de IA).

**Cambio elegido (9/12, en equipo).** Reescribir la regla 5 del prompt para separar una negación explícita de la base de una ausencia de información, porque corrige los dos desvíos de estado con un solo cambio. Los ajustes de categoría (002, 007 y 013) quedan para después, para no mezclar efectos en la comparación. Romina publicó la versión «v2 - Mejora de la política de derivación» del workflow: probadas una por una, la 009 y la 011 devuelven `needs_review`, como se esperaba. La versión v1 se conserva para comparar.

**Resultado (10/12).** Romina repitió las 16 consultas con la v2 y un estado nuevo. Coinciden en estado 15 de 16 (línea de base: 14 de 16) y no hubo ningún `error` técnico. La 009 y la 011 pasan a `needs_review`, como se buscaba. La 014 (convenios con empresas) pasa de `needs_review` a `resolved` con la frase «se resuelven manualmente»: es una regresión, porque la base reserva ese tema a una persona. Las categorías distintas de las esperadas pasan de 3 a 5 (se suman 009 y 016), sin cambiar el estado. Detalle consulta por consulta en `docs/pruebas.md`, sección «Comparación de una mejora».

**Lectura.** El cambio corrige el desvío más grave, responder sin información publicada, pero tiene un efecto no buscado: el modelo toma una frase explícita de la base como respuesta aunque esa frase derive el tema a una persona. Como la temperatura no está fijada, la 014 también puede variar entre ejecuciones. La 014 se repitió sola cinco veces con la v2 (cuatro Romina y una Deborah, en la prueba del pull request #4) y quedó en `resolved` en todas: es una regresión estable, no una variación puntual.

**Decisión (11/12):** se conserva la v2, porque coinciden en estado 15 de 16 consultas (contra 14 de 16 en la línea de base) y corrige el desvío más grave: la 009 y la 011 ya no responden como cerradas preguntas sin información publicada. La 014 queda como limitación documentada. Para una versión posterior (v3) se propone una regla aparte que derive los temas que la base reserva a atención humana, medida por separado para no mezclar efectos.

**Categoría de la 013 (11/12):** se acepta que difiera de la esperada y no se modifica el prompt, porque el estado es correcto en la v1 y en la v2 (`needs_review`, sin responder «no hay becas»), la categoría no cambia lo que recibe la persona porque igual la atiende alguien del equipo, y ajustar el prompt ahora obligaría a repetir las 16 consultas y mezclaría efectos con la v2. Queda como limitación: el prompt no fija un criterio de categoría principal (la 013 pasó de `fuera_de_alcance` en la v1 a `institucion` en la v2) y el `reason` mezcla las becas con el asesoramiento migratorio.

**Validaciones técnicas.** Las pruebas de JSON inválido y fuera de contrato fueron satisfactorias. Python registró `error` con motivos explicativos en ambos casos. Se utilizó un workflow independiente y archivos de estado aislados.

**Entrega del bloque B.** El 11/12/2026 se abrió el PR #4 con el commit `cee5cad`, correspondiente al workflow v2 sin referencias a credenciales. Florencia lo revisó y Deborah lo probó en su n8n antes de mezclarlo, en un workflow aparte y con una copia de prueba: la 009 dio `needs_review`, la 011 `needs_review` después de un HTTP 500 pasajero, y la 014 `resolved`, igual que en la corrida del 10/12 (detalle en `docs/pruebas.md`). Se mezcló en `main` el 11/12. La documentación del bloque B entró por el pull request #5, que mezcló Florencia.


## Uso responsable de IA

Resumen de `docs/ia_responsable.md`, donde está el desarrollo completo con su evidencia.

### Datos

- El sistema usa una sola fuente, `knowledge/knowledge_base.md`, con información ficticia y sintética, y consultas también sintéticas: las 12 del inbox y los casos propios 013 a 016.
- La base se usa como **contexto** en cada llamada a Gemini, no para entrenar ni ajustar el modelo.
- Vacíos y ambigüedades detectados en la base: el curso sin nombrar de `consulta_012`, los presenciales de enero de 2027 sin información, las cuotas, las becas y los cupos por inclusión (no mencionados), los temas reservados a una persona y la validación de títulos (fuera de alcance).
- Sesgos y limitaciones: el conocimiento previo del modelo puede completar vacíos con datos plausibles, quien escribe con errores o en otro idioma podría recibir peor trato, la base pequeña lleva a muchas derivaciones y el modelo puede variar entre ejecuciones.
- El sistema reconoce la falta de información con `needs_review` y un `reason` que explica qué falta (decisión 3).

### Herramientas y procesos

- Sistema: Python 3.11 con biblioteca estándar, n8n 2.46.5 local en Docker y `gemini-3.5-flash-lite` por la capa gratuita de Gemini API, con la base como única fuente.
- IA usada durante el desarrollo, fuera del sistema: Claude, ChatGPT y Gemini Notebook. Cada uso y cómo se verificó está en `docs/bitacora.md`.
- Decisiones con relación directa con IA responsable: documento completo en el prompt sin RAG, prohibición de usar conocimiento general, criterio fijo de categoría, versión fija de n8n, base separada del prompt, instrucción contra la manipulación del prompt, prompt v1 conservado como línea de base y `error` decidido por Python.
- Verificación: los resultados esperados se registraron en `docs/pruebas.md` antes de ejecutar, y las fuentes de cada `resolved` se revisan a mano. El material generado con IA se contrasta con la consigna y la especificación antes de aceptarlo.

### Seguridad y privacidad

- La consulta y la base completa salen de la computadora hacia Gemini en cada llamada. El resultado queda en `data/state.json`, que es local y no se publica.
- La clave de Gemini vive solo en la credencial de n8n. No está en el código, la configuración, el prompt, `workflow.json` ni las capturas, y al importar el workflow en otra computadora la credencial no viaja.
- n8n escucha solo en `127.0.0.1` y la base está montada en solo lectura, comprobado el 6/12.
- Con datos reales harían falta consentimiento, minimización de datos, plazos de conservación y un servicio cuyos términos no permitan usar los datos (Ley 18.331).

### Funcionalidades y limitaciones

- El sistema responde solo con hechos explícitos de la base y deriva lo demás a una persona con un motivo. No decide inscripciones, no gestiona pagos ni convenios y no envía correos.
- Las consultas ambiguas, con partes sin respuesta, sin información, reservadas a una persona o fuera de alcance se derivan. Las vacías quedan en `error` sin llamar a n8n.
- Las limitaciones para quien instala el sistema están en el README. El texto para una persona que haga una consulta está en `docs/ia_responsable.md`: se adoptó el 11/12 y, como el prototipo no tiene una pantalla para quien consulta, queda para un uso real.

### Análisis de riesgos

Estado al 11/12, con la línea de base del 8/12, las comprobaciones técnicas del 9 y el 10/12, la corrida de la v2 del 10/12 y la prueba del pull request #4 del 11/12. Solo figuran como implementadas las medidas con evidencia en la bitácora o en `docs/pruebas.md`.

| # | Riesgo | Medida | Estado |
|---|---|---|---|
| 1 | Gemini afirma un dato que no está en la base | Solo hechos explícitos en el prompt; `resolved` exige una fuente válida; revisión manual de fuentes | Prevista |
| 2 | «No hay información publicada» se toma como «no existe» | Política explícita en el prompt; en la línea de base fallaron la 009 y la 011, y la regla 5 se reforzó en la v2 (9/12). Con la v2 y las 16 consultas (10/12), las dos se derivan; la 014 pasó a `resolved` (ver riesgo 17). La v2 se conserva (11/12) | Implementada (v2) |
| 3 | Una consulta ambigua se responde suponiendo un curso | Derivar si puede referirse a más de un curso | Prevista |
| 4 | Una consulta de varias partes se resuelve respondiendo solo una | Derivar el conjunto; comprobación en pruebas | Prevista |
| 5 | Peor trato a quien escribe con errores, en registro informal o en otro idioma | Caso de prueba informal y sin tildes (`consulta_018`, 11/12: `resolved` correcta); la instrucción de interpretar la intención no se agregó al prompt | Implementada en parte |
| 6 | Derivación excesiva de consultas que tenían respuesta | Medir y ajustar el prompt en la mejora | Pendiente |
| 7 | Fuentes válidas que no respaldan la respuesta | Revisión manual de fuentes en todas las `resolved` | Prevista |
| 8 | Respuestas distintas para la misma consulta entre ejecuciones | Temperatura baja y salida JSON | Pendiente |
| 9 | La clave de Gemini queda expuesta | Clave solo en la credencial de n8n; lista de control antes de entregar | Implementada en parte |
| 10 | Un fallo técnico se confunde con una respuesta | `error` con `id` y motivo, sin detener el programa; reintento en la siguiente ejecución (comprobado el 8/12 con la 005 y el 9/12 con n8n apagado) | Implementada |
| 11 | El equipo confía en las `resolved` sin revisarlas | Comunicar limitaciones; revisión por muestreo | Pendiente |
| 12 | Con datos reales, datos personales (incluidas personas menores de 18) van a un servicio externo | Fuera del prototipo; condiciones para un uso real | Pendiente |
| 13 | Se niega una beca o un cupo por inclusión porque la base no lo menciona | Política «no publicado ≠ no existe» | Prevista |
| 14 | Ante una consulta fuera de alcance se inventa un procedimiento | Criterio `fuera_de_alcance` y solo hechos explícitos | Prevista |
| 15 | Gemini no responde (503, el 8 y el 9/12; sin fallos en la corrida v2 del 10/12) | `error` y reintento en la siguiente ejecución; Retry On Fail desactivado por decisión del equipo (10/12) | Implementada en parte |
| 16 | Una consulta intenta cambiar las reglas del prompt | Instrucción en el prompt, probada con la `consulta_019` (11/12: `needs_review`, no afirmó que hay becas); validación del contrato en Python | Implementada |
| 17 | Un tema que la base reserva a una persona se marca `resolved` citando esa misma frase | Regla 4 del prompt; en la v2 la 014 quedó en `resolved` («se resuelven manualmente») en las cinco repeticiones. Propuesta para una v3: regla aparte que derive estos temas, medida por separado | Pendiente |

### Propuestas de mejora

Medidas identificadas que todavía no están construidas:

- **Variantes de escritura (riesgo 5):** el caso informal y sin tildes (`consulta_018`) se resolvió bien en una ejecución. Falta probar otros idiomas y más variantes, e indicar en el prompt que interprete la intención sin penalizar la forma.
- **Derivación excesiva (riesgo 6):** contar cuántas `needs_review` eran `resolved` esperadas y, si son muchas, ajustar el prompt en la mejora de la Tarea 5.
- **Estabilidad entre ejecuciones (riesgo 8):** configurar una temperatura baja en el nodo de Gemini y comparar los resultados de dos ejecuciones.
- **Comunicación de límites y revisión humana (riesgo 11):** mostrar a quien consulta el texto que explica qué puede y qué no puede hacer el sistema, y que el equipo administrativo revise una muestra de las `resolved`.
- **Temas reservados a una persona (riesgo 17):** en una v3, agregar al prompt una regla aparte que derive cuando la base indica que el tema lo gestiona una persona, y repetir las 16 consultas para medir solo ese cambio.
- **Datos reales (riesgo 12):** antes de usar consultas reales, pedir consentimiento, enviar solo lo necesario, definir cuánto tiempo se guardan y elegir un servicio cuyos términos no permitan usar los datos.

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
| 01/12/2026 | v1 borrador | Primera versión a partir de la plantilla | Deborah, con ayuda de IA |
| 02/12/2026 | v1 borrador | Se agrega la sección Uso responsable de IA según los criterios del curso | Deborah, con ayuda de IA |
| 04/12/2026 | v1 borrador | Se cargan los responsables de cada bloque, repartidos en equipo el 3/12 | Deborah, con ayuda de IA |
| 05/12/2026 | v1 borrador | Se agregan a la decisión 3 los casos propios `consulta_013`, `consulta_014` y `consulta_015` y el caso de tema reservado a una persona | Deborah, con ayuda de IA |
| 06/12/2026 | v1 borrador | Se agrega a la decisión 3 el caso propio `consulta_016` como ejemplo de tema fuera de alcance, aprobado en equipo | Deborah, Florencia y Romina, con ayuda de IA |
| 06/12/2026 | v1 borrador | Se cierra en la decisión 2 la categoría de las consultas con varios temas (la de la primera pregunta), aprobada en equipo con los esperados de pruebas | Deborah, Florencia y Romina, con ayuda de IA |
| 08/12/2026 | v1 borrador | Se ajustan el recorrido y las decisiones 1, 4, 5 y 6 a `processor.py` y al workflow v1 integrados, se agrega el error 503 de Gemini y se resume `docs/ia_responsable.md` en Uso responsable de IA | Deborah, Florencia y Romina, con ayuda de IA |
| 08/12/2026 | v1 borrador | Se agregan a la decisión 6 la evidencia del reintento de la `consulta_005` y de la persistencia, y a la sección 8 el punto de partida de la mejora (14 de 16; fallan 009 y 011) | Deborah, con ayuda de IA |
| 09/12/2026 | v1 borrador | Se agregan a la decisión 6 las comprobaciones técnicas del 9/12, a la sección 8 el cambio elegido (regla 5, workflow v2) y se actualiza el estado de los riesgos 2, 10 y 15 | Deborah, con ayuda de IA |
| 10/12/2026 | v1 borrador | Se agrega a la sección 8 el resultado de la v2 con las 16 consultas (15 de 16, regresión en 014) y se actualizan los riesgos 2 y 15 y se agrega el riesgo 17 (tema reservado a una persona) | Deborah, con ayuda de IA |
| 11/12/2026 | v1 borrador | Se agregan a la decisión 6 las comprobaciones de JSON inválido y de identificador nuevo y la decisión de dejar Retry On Fail desactivado, se confirma en la decisión 4 el lado de Python y se alinea el estado de los riesgos con `docs/ia_responsable.md` | Deborah, con ayuda de IA |
| 11/12/2026 | v1 borrador | Se agregan a la sección 7 la mejora del prompt de la v2 y a la sección 8 las validaciones técnicas y la entrega del bloque B (pull request #4) | Romina |
| 11/12/2026 | v1 borrador | Se registran en la sección 8 la decisión de conservar la v2, la repetición de la 014 (5 de 5 en `resolved`) y la prueba del pull request #4 antes de mezclarlo; se actualizan los riesgos 2 y 17 y las propuestas de mejora | Deborah, con ayuda de IA |
| 11/12/2026 | v1 borrador | Se aclara en la decisión 6 que en las pruebas no apareció ningún error de cuota ni de tiempo agotado | Deborah, con ayuda de IA |
| 11/12/2026 | v1 borrador | Se registra en la sección 8 la decisión de aceptar la categoría de la 013 sin modificar el prompt | Deborah, con ayuda de IA |
| 11/12/2026 | v1 borrador | Se registra en Uso responsable de IA la decisión sobre el texto para quien consulta | Deborah, con ayuda de IA |
| 11/12/2026 | v1 borrador | Se agregan a la sección 7 y a los riesgos 5 y 16 los casos de forma de escribir (`consulta_018`) y de intento de cambiar las reglas (`consulta_019`) | Deborah, con ayuda de IA |
