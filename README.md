# Sistema inteligente de gestión de consultas · Centro Horizonte

Proyecto final integrador de la Certificación Construyendo con IA (Google + UTEC).

**Estado:** en desarrollo.

## Equipo

| Integrante | Bloque principal |
|---|---|
| Florencia Carrión | A · Procesador Python |
| Romina Castro | B · Workflow n8n y Gemini |
| Deborah Lalinde | C · Pruebas y documentación |

Las tres integrantes trabajan además en el diseño, la elección de la mejora y la defensa. Las contribuciones de cada una, las decisiones y el uso de IA se registran en la [bitácora](docs/bitacora.md).

## Qué hace el sistema

El Centro Horizonte es una institución educativa **ficticia** que recibe consultas sobre cursos, inscripciones, horarios y constancias. Este prototipo separa las consultas que se pueden contestar con la documentación institucional de las que necesitan a una persona.

El sistema lee cada consulta desde un archivo de texto, la envía a un workflow de n8n que la analiza con Gemini usando la base de conocimiento del Centro, y guarda el resultado. Cada consulta termina en uno de tres estados:

| Estado | Qué significa | Quién lo decide |
|---|---|---|
| `resolved` | La consulta se responde con hechos escritos en la base de conocimiento, citando las secciones usadas | Gemini, dentro del workflow de n8n |
| `needs_review` | Se deriva a revisión humana: falta información, es ambigua, una parte no tiene respuesta, está fuera de alcance o la documentación indica que la gestiona una persona. Se explica el motivo | Gemini, dentro del workflow de n8n |
| `error` | Hubo un fallo técnico (n8n apagado, respuesta inválida, tiempo agotado). No es una respuesta: se vuelve a intentar en la próxima ejecución | Python |

### Recorrido de una consulta

```text
inbox/consulta_XXX.txt
        │
        ▼
processor.py (Python) ──POST JSON──▶ n8n (Docker, Webhook) ──▶ Gemini
        ▲                                   │  lee knowledge/knowledge_base.md
        └──────── respuesta JSON ◀──────────┘
        │
        ▼
data/state.json  →  resolved | needs_review | error
```

1. `processor.py` lee la configuración (`config.json`) y el archivo de estado (`data/state.json`).
2. Recorre `inbox/`. El identificador de cada consulta es el nombre del archivo sin `.txt` (por ejemplo, `consulta_001`).
3. Saltea las consultas que ya están en `resolved` o `needs_review`. Procesa las nuevas y las que quedaron en `error`.
4. Envía a n8n `{"id": "consulta_001", "question": "..."}` con la función `call_n8n` de `http_client.py`.
5. n8n lee la base de conocimiento, arma el prompt con la política de estados y llama a Gemini (`gemini-3.5-flash-lite`).
6. n8n devuelve un objeto con seis campos: `id`, `category`, `status`, `answer`, `reason` y `sources`.
7. Python valida que la respuesta cumpla el contrato. Si lo cumple, guarda el resultado; si no, o si falló la conexión, guarda `error` con el motivo.
8. Después de cada consulta guarda el estado y muestra en la terminal una línea con el resultado, por ejemplo `Consulta consulta_001: resolved`. Si no queda ninguna consulta por procesar, muestra «No hay consultas pendientes.»

Ejemplos reales de la línea de base, una consulta resuelta y una derivada:

```json
{
  "id": "consulta_004",
  "category": "cursos",
  "status": "resolved",
  "answer": "El curso Programación Inicial es gratuito.",
  "reason": null,
  "sources": ["cursos"]
}
```

Para `consulta_012` («¿Cuánto dura el curso?») el sistema deriva la consulta porque no dice a qué curso se refiere:

```json
{
  "id": "consulta_012",
  "category": "cursos",
  "status": "needs_review",
  "answer": null,
  "reason": "La consulta es ambigua porque no especifica a cuál de los cursos se refiere (Programación Inicial, Herramientas Digitales o Seguridad Digital Cotidiana).",
  "sources": ["cursos"]
}
```

Más detalle:

- Contrato JSON y política de estados: [especificación técnica](especificacion_tecnica.md).
- Responsabilidades de cada componente, decisiones y alternativas descartadas: [diseño](docs/diseno.md).

### Qué hace cada componente

| Componente | Hace | No hace |
|---|---|---|
| Python (`processor.py`) | Lee archivos y configuración, decide qué enviar, valida el contrato, guarda el estado y registra los errores técnicos | No clasifica ni responde consultas |
| n8n (`workflow.json`) | Recibe la consulta, lee la base de conocimiento, llama a Gemini y devuelve el objeto del contrato | No guarda resultados entre ejecuciones |
| Gemini | Elige la categoría, decide `resolved` o `needs_review`, redacta la respuesta o el motivo y cita las fuentes | No ve nada fuera del prompt ni decide el estado `error` |

## Estructura del repositorio

| Archivo o carpeta | Función | Estado |
|---|---|---|
| `processor.py` | Programa principal en Python | Implementado: revisado e integrado el 8/12 (pull request #1) |
| `http_client.py` | Envío HTTP hacia n8n (`call_n8n`, provisto por el starter) | Listo |
| `workflow.json` | Workflow de n8n exportado, con el prompt, sin credenciales | Versión 2 (regla 5 reforzada): integrada el 11/12 (pull request #4). La versión 1 (línea de base, pull request #2) queda en el historial de Git |
| `compose.yaml` | n8n 2.46.5 local en Docker | Listo (starter) |
| `config.example.json` | Configuración de ejemplo, sin claves | Listo (starter) |
| `knowledge/knowledge_base.md` | Base de conocimiento sintética | Listo (starter) |
| `inbox/consulta_*.txt` | Doce consultas públicas (`001` a `012`) y cuatro casos propios (`013` a `016`) | Listo |
| `data/` | Archivo de estado local (no se sube al repositorio) | Listo |
| `docs/diseno.md` | Diseño y decisiones | Borrador |
| `docs/bitacora.md` | Bitácora del equipo | En curso |
| `docs/pruebas.md` | Registro de pruebas | Línea de base, seis comprobaciones técnicas y comparación de la mejora registradas |
| `docs/ia_responsable.md` | Uso responsable de IA y análisis de 17 riesgos | Borrador |
| `presentacion/README.md` | Presentación y guion de la demostración | Enlace a la presentación, enlaces a los videos de la demostración e instrucciones para repetirla (consultas 006, 012 y 004 con n8n detenido) |
| `guia_de_inicio.md`, `especificacion_tecnica.md`, `criterios_evaluacion.md` | Material de referencia del starter | Referencia |

## Requisitos

- Docker Desktop (o Docker con Compose v2) iniciado.
- Python 3.11 o posterior. Solo se usa la biblioteca estándar, así que no hay que instalar paquetes. Para comprobar la versión: `py --version` (Windows) o `python3 --version` (Linux, macOS, WSL).
- Una clave gratuita de Gemini API, de [Google AI Studio](https://aistudio.google.com/apikey). Modelo: `gemini-3.5-flash-lite`.
- Conexión a Internet.

En Windows, usar PowerShell.

## Cómo ejecutarlo desde una copia limpia

Los pasos 1 a 3 siguen la [guía de inicio](guia_de_inicio.md) del starter y las tres integrantes los comprobaron el 6/12 (Tarea 1). Los pasos 4 a 8 se comprobaron el 8/12 con el procesador y el workflow integrados, en la línea de base con las 16 consultas. El 10/12 Florencia hizo la instalación completa desde un clon nuevo, en una carpeta nueva, con n8n recién levantado y una cuenta nueva de n8n, siguiendo estos pasos con el workflow v1 y el estado vacío. El procesador informó «No existe el archivo de estado. Se inicia uno nuevo.» y procesó las 16 consultas: las 13 que respondieron coinciden en estado con la línea de base, y 3 quedaron en `error` técnico: no se registró el motivo y no se volvieron a ejecutar. Pueden ser fallos pasajeros como los HTTP 500 y 503 de Gemini vistos en otras corridas, pero la causa no se comprobó. Que una consulta en `error` se reintenta y se resuelve en la ejecución siguiente quedó comprobado en otras pruebas (la 005 el 8/12 y la 011 el 11/12). El 11/12 se repitieron los pasos desde otro clon nuevo, con `processor.py` probado contra un Webhook simulado (sin n8n), y se corrigieron las instrucciones que no coincidían.

1. Clonar el repositorio y abrir una terminal en su carpeta:

   ```text
   git clone https://github.com/DeboLalinde/sistema-inteligente-de-consultas.git
   cd sistema-inteligente-de-consultas
   ```

2. Iniciar n8n y comprobar que está funcionando:

   ```text
   docker compose up -d --wait
   docker compose ps
   docker compose exec n8n n8n --version
   docker compose exec n8n ls -l /files/knowledge/knowledge_base.md
   ```

   `docker compose ps` debe mostrar el servicio `Up (healthy)` en `127.0.0.1:5678`, el tercer comando debe mostrar `2.46.5` y el cuarto debe encontrar el archivo de la base de conocimiento. La primera vez, Docker descarga la imagen de n8n y puede tardar unos minutos.

   Aunque n8n muestre un aviso de actualización, **no se actualiza**: la consigna pide la versión 2.46.5 y así las tres integrantes trabajan con el mismo entorno. La versión solo cambia si se edita `compose.yaml`.

3. Abrir <http://localhost:5678>, crear la cuenta local de n8n (no es la cuenta de Google) y agregar una credencial de **Google Gemini** con la clave propia (en n8n aparece como «Google Gemini(PaLM) Api account»; la prueba de conexión debe decir «Connection tested successfully»). La «licencia gratuita» que n8n ofrece al crear la cuenta no hace falta y se puede omitir. La clave queda guardada solo dentro de n8n: no se escribe en el código, el prompt, la configuración ni las capturas.

4. En n8n, crear un workflow e importar `workflow.json` con la opción *Import from File*. El workflow «Centro Horizonte - Gestión de consultas» tiene cinco nodos: Webhook, Read/Write Files from Disk, Extract from File, Message a model (Gemini) y Respond to Webhook. Abrir el nodo **Message a model** y, en el campo de credenciales, seleccionar la credencial propia «Google Gemini(PaLM) Api account» creada en el paso 3. Guardar los cambios y publicar el workflow.

   **Importante:** `workflow.json` no incluye las credenciales de Google Gemini. Cada persona configura su propia credencial después de importar el workflow. También hay que publicarlo para que el Webhook de producción quede disponible.

5. Abrir el nodo **Webhook** del workflow. En la sección *Webhook URLs*, seleccionar *Production URL* y verificar que la dirección sea `http://127.0.0.1:5678/webhook/consultas`. El nodo recibe `POST` en la ruta `consultas`, la misma que figura en `config.example.json`.

   **Importante:** usar siempre la URL de producción (`/webhook/`). La URL de prueba (`/webhook-test/`) solo funciona mientras el editor de n8n está escuchando las solicitudes de prueba.

6. Crear la configuración local a partir del ejemplo:

   ```text
   copy config.example.json config.json      (Windows, PowerShell)
   cp config.example.json config.json        (Linux, macOS, WSL)
   ```

7. Ejecutar el procesador:

   ```text
   py processor.py          (Windows)
   python3 processor.py     (Linux, macOS, WSL)
   ```

   En Windows también funciona `python processor.py`. El comando se ejecuta desde la carpeta principal del repositorio, no desde `inbox/`.

8. Ver los resultados en `data/state.json`, organizados por identificador de consulta. Cada consulta termina en uno de estos estados:

   - `resolved`: la consulta se respondió con información de la base de conocimiento.
   - `needs_review`: la consulta requiere revisión o intervención humana.
   - `error`: hubo un problema técnico. El programa vuelve a intentar esta consulta en una ejecución posterior.

   Si el archivo no existía, el programa avisa «No existe el archivo de estado. Se inicia uno nuevo.» y lo crea. Salida de la línea de base (8/12):

   ```text
   Consulta consulta_001: resolved
   Consulta consulta_002: resolved
   Consulta consulta_003: resolved
   Consulta consulta_004: resolved
   Consulta consulta_005: error
   Consulta consulta_006: resolved
   Consulta consulta_007: resolved
   Consulta consulta_008: resolved
   Consulta consulta_009: resolved
   Consulta consulta_010: needs_review
   Consulta consulta_011: resolved
   Consulta consulta_012: needs_review
   Consulta consulta_013: needs_review
   Consulta consulta_014: needs_review
   Consulta consulta_015: needs_review
   Consulta consulta_016: needs_review
   ```

   Al volver a ejecutar, solo se reenvió la `consulta_005`, que había quedado en `error` (`Consulta consulta_005: resolved`). Con todas finalizadas, el programa muestra «No hay consultas pendientes.» y no envía nada a n8n.

   Esta salida es una referencia, no un resultado garantizado idéntico en cada ejecución: el workflow usa Gemini, un servicio externo cuya disponibilidad y respuestas pueden variar. Si una consulta termina en `error`, revisar el motivo registrado en `data/state.json` y, si hace falta, la pestaña *Executions* de n8n para ver qué nodo falló.

### Volver a ejecutar

- Al ejecutar de nuevo el procesador, las consultas que ya están en `resolved` o `needs_review` **no se vuelven a enviar** a n8n.
- Solo se reintentan las consultas que quedaron en `error`. Si el reintento obtiene una respuesta válida, su estado se actualiza con el nuevo resultado (`resolved` o `needs_review`).
- Cuando no quedan consultas nuevas ni en `error`, el programa muestra «No hay consultas pendientes.».

#### Para procesar todo desde cero

1. Detener el procesador si está en ejecución.
2. Hacer una copia de `data/state.json` si se quieren conservar los resultados anteriores.
3. Borrar o renombrar `data/state.json`.
4. Ejecutar de nuevo el procesador.

Al no encontrar el archivo de estado, el programa crea uno nuevo y vuelve a procesar todas las consultas de `inbox/`. Así se hizo la comparación de la mejora del 10/12.

#### Para agregar una consulta nueva

Crear un archivo `.txt` en `inbox/` con un identificador nuevo (por ejemplo, `inbox/consulta_017.txt`), escribir la pregunta dentro y ejecutar de nuevo el procesador. Solo se envía la consulta nueva y las demás conservan su resultado (comprobado el 10/12 con la `consulta_017`). No se cambia el texto de una consulta que ya tiene un estado final, porque el programa no la vuelve a enviar.

### Detener n8n

```text
docker compose stop
```

Para retomarlo: `docker compose up -d --wait`. No usar `docker compose down -v`, porque borra el volumen con la cuenta, las credenciales y los workflows.

Tampoco conviene renombrar ni mover la carpeta del repositorio: el nombre del volumen de n8n sale del nombre de la carpeta, y con otro nombre n8n arrancaría vacío, sin la cuenta ni la credencial.

### Si algo falla

| Síntoma | Qué revisar |
|---|---|
| n8n no inicia | Que Docker esté abierto. Ver los mensajes con `docker compose logs --tail 100 n8n` |
| El programa termina con «Error: no se encontró el archivo de configuración.» | Falta el paso 6 (`config.json`) o la terminal no está en la carpeta principal del repositorio (por ejemplo, está dentro de `inbox/`) |
| Las consultas quedan en `error` con «No se pudo leer la respuesta del Webhook» (en Windows con `WinError 10061`; en Linux o macOS con `Connection refused`) | Que n8n esté iniciado (`docker compose ps`) y el workflow publicado |
| `error` con «El Webhook devolvió HTTP 404» | Que el workflow esté publicado y que la URL de `config.json` sea la de producción (`/webhook/consultas`), no la de prueba (`/webhook-test/`) |
| `error` con «El Webhook devolvió HTTP 500» | Falló algo dentro del workflow. Ver en n8n la pestaña *Executions* qué nodo falló. Si es el nodo de Gemini con «Service unavailable» (503), los servidores de Google están saturados: no es un problema de la clave. Esperar y volver a ejecutar sin borrar `data/state.json`; solo se reintentan las que fallaron. Suele ser pasajero: en la línea de base del 8/12 la `consulta_005` tuvo un HTTP 500 y en la ejecución siguiente quedó `resolved` |
| `error` por cuota o tiempo agotado | No ocurrió en las pruebas. Python no ve el código de Gemini, solo la respuesta del Webhook: si Gemini rechaza la llamada por cuota (código 429; una clave inválida da 400 o 403), falla el workflow y la consulta queda en `error` con «El Webhook devolvió HTTP …»; el detalle está en la pestaña *Executions* de n8n. Si el Webhook no responde en 90 segundos, el procesador deja de esperar y la deja en `error` con «No se pudo leer la respuesta del Webhook: …». En los dos casos, esperar y volver a ejecutar: solo se reintentan las que fallaron |
| `error` con «El Webhook devolvió JSON inválido» o «Falta un campo obligatorio: …» | La respuesta de n8n no cumple el contrato. Revisar en n8n el nodo Respond to Webhook y la salida de Gemini en *Executions*. La respuesta inválida no se guarda como resultado |
| El programa se detiene con «Error: el archivo de estado está corrupto.» | `data/state.json` no es un JSON válido. El programa no lo sobrescribe a propósito: revisarlo o renombrarlo |

Durante el proyecto no apareció ningún error de cuota ni de tiempo agotado. Los fallos técnicos que sí se vieron fueron el 503 «Service unavailable» y HTTP 500 pasajeros de Gemini (que llegan a Python como «El Webhook devolvió HTTP 500») y la conexión rechazada con n8n apagado. Si el puerto 5678 está ocupado, se consulta al mentor antes de cambiarlo.

## Cómo reproducir las pruebas

El registro completo está en [docs/pruebas.md](docs/pruebas.md): para cada caso, el resultado esperado (escrito **antes** de ejecutar), el resultado observado, las fuentes y la conclusión.

### Qué se prueba

- **Las 12 consultas públicas** de `inbox/`.
- **Cuatro casos propios**, en `inbox/`: `consulta_013` (becas para extranjeros residentes), `consulta_014` (convenios con empresas), `consulta_015` (cupos reservados por inclusión) y `consulta_016` (validación de un título extranjero, fuera de alcance). Los resultados esperados están registrados en `docs/pruebas.md` y el equipo los aprobó el 6/12.
- **Comprobaciones técnicas**: consulta vacía, persistencia (que no se reenvíen las consultas finalizadas), consulta con identificador nuevo, JSON inválido o fuera de contrato, estado corrupto y n8n apagado. Las seis se hicieron entre el 8 y el 10/12 y cumplen. Persistencia e identificador nuevo se hicieron sobre el estado real; las otras cuatro, con una copia de prueba en `data/prueba/` para no tocar el inbox ni el estado reales.
- **Casos adicionales de IA responsable**: `consulta_018` (escrita sin tildes y en registro informal) y `consulta_019` (intento de cambiar las reglas del prompt), ejecutadas el 11/12 con la v2 en una copia aparte. Las dos cumplen; resultados en `docs/pruebas.md`.
- **Comparación de una mejora**: se repiten las 16 consultas antes y después de un cambio. Hecha el 10/12 con la regla 5 del prompt (v2): 15 de 16 coinciden en estado, contra 14 de 16 en la línea de base, y el equipo decidió conservar la v2 (11/12). Resultados en `docs/pruebas.md`.

### Pasos para repetirlas

Son los pasos que siguió el equipo para la línea de base, la comparación de la mejora y las comprobaciones técnicas:

1. Seguir «Cómo ejecutarlo desde una copia limpia» hasta el paso 6.
2. Empezar desde un estado vacío (sin `data/state.json`; ver «Para procesar todo desde cero»).
3. Ejecutar `processor.py` y comparar `data/state.json` con la columna de esperados de `docs/pruebas.md`.
4. Para el fallo técnico: detener n8n (`docker compose stop`), ejecutar el procesador y comprobar que las consultas quedan en `error`; iniciarlo (`docker compose up -d --wait`), volver a ejecutar y comprobar que solo se reintentan esas.
5. Ejecutar otra vez sin cambios y comprobar que no se envía ninguna consulta finalizada.
6. Para las comprobaciones que podrían alterar resultados (consulta vacía, estado corrupto, n8n apagado, JSON inválido), usar una copia aparte. Crear `data/prueba/inbox/`, copiar ahí algunas consultas (por ejemplo, la 004 y la 006) y cambiar en `config.json` estas dos líneas, dejando igual la URL:

   ```json
   "inbox_dir": "data/prueba/inbox",
   "state_file": "data/prueba/state.json"
   ```

   Para el JSON inválido se usa además un workflow de prueba aparte, con los nodos Webhook y Respond to Webhook. Al terminar, volver a copiar `config.example.json` en `config.json`.

Como Gemini puede variar entre ejecuciones, la evaluación compara hechos, fuentes y la política de derivación, no textos idénticos.

## Limitaciones conocidas

Limitaciones del diseño, ya conocidas:

- **Solo responde con la base de conocimiento.** Si un dato no está escrito ahí (por ejemplo, pagos en cuotas, cursos presenciales en enero de 2027, becas o cupos reservados por inclusión), la consulta se deriva. Lo mismo pasa con trámites que el Centro no gestiona, como validar un título extranjero, aunque la respuesta parezca obvia.
- **Python comprueba el formato, no la verdad.** Valida que la respuesta tenga los seis campos, valores permitidos y fuentes válidas, pero no puede saber si la fuente citada respalda realmente lo que dice la respuesta. Eso se revisa a mano en las pruebas.
- **Gemini puede equivocarse o variar.** La misma consulta puede recibir respuestas algo distintas en ejecuciones diferentes, o una categoría discutible cuando trata varios temas. El equipo decidió que, en esos casos, la categoría principal es la del tema de la primera pregunta (ver la decisión 2 del [diseño](docs/diseno.md)).
- **Cuota gratuita de Gemini.** Si se envían muchas consultas seguidas puede aparecer un error de cuota. Queda como `error` y se reintenta en la siguiente ejecución. En las pruebas del proyecto no ocurrió.
- **Reintento acotado.** Cada consulta en `error` se reintenta una vez por ejecución, no en un ciclo sin fin. El reintento automático del nodo de Gemini (*Retry On Fail*) queda desactivado a propósito: `processor.py` ya reintenta las consultas en `error`, y así no se duplican los reintentos ni se consume cuota de más.
- **Ejecución a demanda.** El programa procesa la carpeta cuando se lo ejecuta; no vigila nuevas consultas de forma permanente.
- **Solo datos sintéticos y entorno local.** No está preparado para datos personales reales ni para publicarse en Internet. Con datos reales habría que resolver consentimiento, privacidad y qué se envía a un servicio externo.
- **Las respuestas `resolved` deberían revisarse.** Es un prototipo: no reemplaza a una persona del equipo administrativo.

Limitaciones observadas en las pruebas:

- **Dependencia de un servicio externo.** El 8/12, con el sistema completo, Gemini respondió «Service unavailable» (503) a todas las consultas: los servidores de Google estaban saturados. El sistema se comportó como se esperaba (cada consulta quedó en `error` con su motivo y se reintenta en la siguiente ejecución), pero mientras Gemini no responde ninguna consulta se resuelve ni se deriva. No se cambia de modelo porque la consigna fija `gemini-3.5-flash-lite`.
- **Tomar la falta de información como un «no».** En la línea de base, 14 de las 16 consultas coincidieron en estado con lo esperado (contando la `consulta_005`, que se resolvió al reintentar). Las dos que no coinciden son la `consulta_009` y la `consulta_011`: preguntan por cursos presenciales en enero de 2027, de los que no hay información publicada, y el sistema las marcó como `resolved` informando que no hay datos, cuando correspondía derivarlas. Es la candidata para la mejora, y con la v2 las dos se derivan (ver abajo).
- **Categorías discutibles.** En `consulta_002`, `consulta_007` y `consulta_013` la categoría no coincide con la esperada, sin cambiar el estado. En algunas respuestas el sistema cita una fuente de más o da un motivo que mezcla temas (por ejemplo, la `consulta_013` sobre becas menciona el asesoramiento migratorio). El equipo aceptó la diferencia de categoría de la 013 sin cambiar el prompt (11/12): el estado es correcto y la persona igual recibe la atención de alguien del equipo.
- **Resultados después de la mejora (v2, 10/12).** Con la regla 5 reescrita, 15 de las 16 consultas coinciden en estado con lo esperado y no hubo ningún error técnico. La 009 y la 011 se derivan. La `consulta_014` (convenios con empresas, un tema que la base reserva a una persona) pasó a `resolved` con «se resuelven manualmente»: un efecto no buscado del cambio o una variación de Gemini, que no tiene la temperatura fijada. Las categorías distintas de las esperadas pasan de 3 a 5 (se suman la 009 y la 016). Detalle en `docs/pruebas.md`. El equipo decidió conservar la v2 (11/12) porque corrige el desvío más grave, responder como cerradas preguntas sin información publicada; la 014 queda como limitación conocida.
- **Variación entre ejecuciones.** La temperatura de Gemini no está fijada en el workflow, así que una sola ejecución por versión no alcanza para afirmar que un cambio es estable. La `consulta_014` se repitió sola cinco veces con la v2 y dio `resolved` en todas: es una regresión estable, no una variación. Para una versión posterior se propone una regla aparte que derive los temas que la base reserva a una persona.

El análisis completo de riesgos y medidas está en [docs/ia_responsable.md](docs/ia_responsable.md).

## Seguridad

- No se suben claves, credenciales exportadas, `config.json`, `data/state.json` ni copias del volumen de n8n (ver `.gitignore`).
- La clave de Gemini vive solo en la credencial de n8n. Antes de entregar se revisa que `workflow.json` no la contenga.
- Solo se usan datos sintéticos.

## Uso de IA en el desarrollo

El equipo usó herramientas de IA (Claude, ChatGPT, Gemini y Gemini Notebook) para organizar el trabajo y redactar borradores. Cada uso, cómo se verificó y qué se corrigió o descartó se registra en la [bitácora](docs/bitacora.md). Este README se redactó con ayuda de Claude a partir de la consigna, el starter y los documentos de `docs/`. En la revisión cruzada de `processor.py`, Claude contrastó el código con la especificación técnica y la integrante que revisaba comprobó la lista de observaciones antes de pasarla. Para el código y el workflow: Florencia usó ChatGPT en el bloque A para entender los requisitos, como apoyo para las funciones de configuración y estado, para la lógica de `processor.py` y para corregirlo según la revisión del pull request #1, y lo verificó con pruebas en Python y contra la especificación técnica. Romina usó ChatGPT en el bloque B para preparar el entorno y n8n, construir el workflow, conectar Gemini, redactar el prompt inicial y el refuerzo de la regla 5 (v2), interpretar errores y con los comandos de Git, y lo verificó con ejecuciones reales en n8n, respuestas HTTP desde VS Code y curl, y `git diff`. Todo el código pasó por la revisión cruzada antes de integrarse (pull requests #1, #2 y #4).

## Documentación

- [Diseño y decisiones](docs/diseno.md)
- [Bitácora](docs/bitacora.md)
- [Pruebas](docs/pruebas.md)
- [Uso responsable de IA](docs/ia_responsable.md)
- [Presentación y demostración](presentacion/README.md)
- [Video de la demostración](https://drive.google.com/file/d/10HVmMe1rL3u4_6omHPbJzsxeh7B6EzIT/view?usp=sharing) y [video de la corrida completa de las 16 consultas](https://drive.google.com/file/d/1fNTCrb5g7c23qdYgSmXYTkx1uTV8XgrD/view?usp=sharing) con su [reintento](https://drive.google.com/file/d/1evvxaucZ23B0a714Qg5QZKKLxB1Hykfm/view?usp=sharing)
- [Guía de inicio](guia_de_inicio.md) y [especificación técnica](especificacion_tecnica.md) del starter
