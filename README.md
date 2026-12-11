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
| `workflow.json` | Workflow de n8n exportado, con el prompt, sin credenciales | Versión 1 (línea de base): integrada el 8/12 (pull request #2) |
| `compose.yaml` | n8n 2.46.5 local en Docker | Listo (starter) |
| `config.example.json` | Configuración de ejemplo, sin claves | Listo (starter) |
| `knowledge/knowledge_base.md` | Base de conocimiento sintética | Listo (starter) |
| `inbox/consulta_*.txt` | Doce consultas públicas (`001` a `012`) y cuatro casos propios (`013` a `016`) | Listo |
| `data/` | Archivo de estado local (no se sube al repositorio) | Listo |
| `docs/diseno.md` | Diseño y decisiones | Borrador |
| `docs/bitacora.md` | Bitácora del equipo | En curso |
| `docs/pruebas.md` | Registro de pruebas | Línea de base y prueba de persistencia registradas |
| `docs/ia_responsable.md` | Uso responsable de IA y análisis de 14 riesgos | Borrador |
| `presentacion/README.md` | Presentación y guion de la demostración | Borrador |
| `guia_de_inicio.md`, `especificacion_tecnica.md`, `criterios_evaluacion.md` | Material de referencia del starter | Referencia |

## Requisitos

- Docker Desktop (o Docker con Compose v2) iniciado.
- Python 3.11 o posterior. Solo se usa la biblioteca estándar, así que no hay que instalar paquetes. Para comprobar la versión: `python --version` (Windows) o `python3 --version` (Linux, macOS, WSL).
- Una clave gratuita de Gemini API, de [Google AI Studio](https://aistudio.google.com/apikey). Modelo: `gemini-3.5-flash-lite`.
- Conexión a Internet.

En Windows, usar PowerShell.

## Cómo ejecutarlo desde una copia limpia

Los pasos 1 a 3 siguen la [guía de inicio](guia_de_inicio.md) del starter y las tres integrantes los comprobaron el 6/12 (Tarea 1). Los pasos 4 a 8 se comprobaron el 8/12 con el procesador y el workflow integrados, en la línea de base con las 16 consultas.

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


4. En n8n, crear un workflow e importar el archivo workflow.json mediante la opción Import from File. Abrir el nodo Message a model (Gemini). En el campo de credenciales, seleccionar la cuenta propia de Google Gemini(PaLM) Api account, creada previamente en n8n. Guardar los cambios y publicar el workflow.
IMPORTANTE: el archivo workflow.json no incluye las credenciales de Google Gemini. Cada persona debe configurar su propia credencial después de importar el workflow. También es necesario publicarlo para que el Webhook de producción quede disponible.

5. Abrir el nodo Webhook del workflow en n8n. En la sección Webhook URLs, seleccionar Production URL. Verificar que la dirección sea: http://127.0.0.1:5678/webhook/consultas. Esta URL debe coincidir con la configurada en config.example.json.
IMPORTANTE: utilizar siempre la URL de producción (/webhook/). No utilizar la URL de prueba (/webhook-test/), ya que esta última solo funciona mientras el editor de n8n está escuchando las solicitudes de pruba.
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
   py processor.py      (Windows)
   python3 processor.py     (Linux, macOS, WSL)
   ```

8. Los resultados del procesamiento se guardan en data/state.json, organizados por identificador de consulta.

Cada consulta puede finalizar con uno de estos estados:

-resolved: la consulta fue respondida correctamente.
-needs_review: la consulta requiere revisión o intervención humana.
-error: ocurrió un problema durante el procesamiento. El programa puede volver a intentar esta consulta en una ejecución posterior.
Si el archivo no existía, el programa avisa «No existe el archivo de estado. Se inicia uno nuevo.» y lo crea. Salida de la línea de base (8/12):
   py processor.py          (Windows)
   python3 processor.py     (Linux, macOS, WSL)
   ```

   En Windows también funciona `python processor.py`. El comando se ejecuta desde la carpeta principal del repositorio, no desde `inbox/`.

8. Ver los resultados en `data/state.json`, organizados por identificador de consulta. Cada consulta termina en uno de estos estados:

   - `resolved`: la consulta se respondió con información de la base de conocimiento.
   - `needs_review`: la consulta requiere revisión o intervención humana.
   - `error`: hubo un problema técnico. El programa vuelve a intentar esta consulta en una ejecución posterior.

   Si el archivo no existía, el programa avisa «No existe el archivo de estado. Se inicia uno nuevo.» y lo crea. Salida de la línea de base (8/12):
>>>>>>> origin/main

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

  Nota: estos resultados son una referencia de ejecución, no una salida garantizada idéntica en todos los intentos. El workflow utiliza Gemini, un servicio externo cuya disponibilidad y respuestas pueden variar.

Si alguna consulta finaliza con error, revisar el motivo registrado en data/state.json y, si es necesario, consultar las ejecuciones de n8n para identificar el nodo que produjo el fallo.


   Esta salida es una referencia, no un resultado garantizado idéntico en cada ejecución: el workflow usa Gemini, un servicio externo cuya disponibilidad y respuestas pueden variar. Si una consulta termina en `error`, revisar el motivo registrado en `data/state.json` y, si hace falta, la pestaña *Executions* de n8n para ver qué nodo falló.

### Volver a ejecutar


- Al ejecutar nuevamente el procesador, las consultas que ya tienen estado resolved o needs_review no se vuelven a enviar a n8n.

- Solamente se reintentan las consultas que quedaron con estado error.

- Si una consulta reintentada obtiene una respuesta válida, su estado se actualiza con el nuevo resultado (resolved o needs_review).

- Cuando no quedan consultas nuevas ni consultas con estado error, el programa muestra: No hay consultas pendientes.

####Para procesar todo desde cero:

1.Detener el procesador si está en ejecución.

2.Hacer una copia de seguridad de data/state.json, si se desea conservar los resultados anteriores.

3.Eliminar o renombrar data/state.json.

4.Ejecutar nuevamente el procesador.

Al no encontrar el archivo de estado, el programa crea uno nuevo y vuelve a procesar las consultas disponibles en inbox/.

####Para agregar una consulta nueva:

Crear un archivo .txt en la carpeta inbox/ con un identificador nuevo, por ejemplo:

inbox/consulta_017.txt

Escribir la pregunta dentro del archivo y ejecutar nuevamente el procesador. No modificar el contenido de una consulta que ya tenga un estado final (resolved o needs_review), ya que el programa no la volverá a enviar automáticamente.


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
| Las consultas quedan en `error` con «No se pudo leer la respuesta del Webhook» (en Windows, con `WinError 10061`: conexión rechazada) | Que n8n esté iniciado (`docker compose ps`) y el workflow publicado |
| `error` con «HTTP 404» | Que la URL de `config.json` sea la de producción y coincida con la ruta del Webhook |
| `error` con «El Webhook devolvió HTTP 500» | Falló algo dentro del workflow. Ver en n8n la pestaña *Executions* qué nodo falló. Si es el nodo de Gemini con «Service unavailable» (503), los servidores de Google están saturados: no es un problema de la clave. Esperar y volver a ejecutar sin borrar `data/state.json`; solo se reintentan las que fallaron. Suele ser pasajero: en la línea de base del 8/12 la `consulta_005` tuvo un HTTP 500 y en la ejecución siguiente quedó `resolved` |
| `error` por cuota o tiempo agotado | Límites de la capa gratuita de Gemini (la cuota agotada es el código 429; una clave inválida da 400 o 403). Esperar y volver a ejecutar: solo se reintentan las que fallaron |
| `error` con «El Webhook devolvió JSON inválido» o «Falta un campo obligatorio: …» | La respuesta de n8n no cumple el contrato. Revisar en n8n el nodo Respond to Webhook y la salida de Gemini en *Executions*. La respuesta inválida no se guarda como resultado |
| El programa se detiene con «Error: el archivo de estado está corrupto.» | `data/state.json` no es un JSON válido. El programa no lo sobrescribe a propósito: revisarlo o renombrarlo |

Mensajes de cuota y de tiempo agotado: **[A confirmar]**. Si el puerto 5678 está ocupado, se consulta al mentor antes de cambiarlo.

## Cómo reproducir las pruebas

El registro completo está en [docs/pruebas.md](docs/pruebas.md): para cada caso, el resultado esperado (escrito **antes** de ejecutar), el resultado observado, las fuentes y la conclusión.

### Qué se prueba

- **Las 12 consultas públicas** de `inbox/`.
- **Cuatro casos propios**, en `inbox/`: `consulta_013` (becas para extranjeros residentes), `consulta_014` (convenios con empresas), `consulta_015` (cupos reservados por inclusión) y `consulta_016` (validación de un título extranjero, fuera de alcance). Los resultados esperados están registrados en `docs/pruebas.md` y el equipo los aprobó el 6/12.
- **Comprobaciones técnicas**, con una copia de prueba en `data/prueba/` para no tocar el inbox ni el estado reales: consulta vacía, persistencia (que no se reenvíen las consultas finalizadas), consulta con identificador nuevo, JSON inválido o fuera de contrato, estado corrupto y n8n apagado. Las seis se hicieron entre el 8 y el 10/12 y cumplen.
- **Comparación de una mejora**: se repiten las 16 consultas antes y después de un cambio. Hecha el 10/12 con la regla 5 del prompt (v2): 15 de 16 coinciden en estado, contra 14 de 16 en la línea de base. Resultados en `docs/pruebas.md`.

### Pasos para repetirlas

Son los pasos que siguió el equipo para la línea de base, la comparación de la mejora y las comprobaciones técnicas:

1. Seguir «Cómo ejecutarlo desde una copia limpia» hasta el paso 6.
2. Empezar desde un estado vacío (sin `data/state.json`; ver «Para procesar todo desde cero»).
3. Ejecutar `processor.py` y comparar `data/state.json` con la columna de esperados de `docs/pruebas.md`.
4. Para el fallo técnico: detener n8n (`docker compose stop`), ejecutar el procesador y comprobar que las consultas quedan en `error`; iniciarlo (`docker compose up -d --wait`), volver a ejecutar y comprobar que solo se reintentan esas.
5. Ejecutar otra vez sin cambios y comprobar que no se envía ninguna consulta finalizada.
6. Para las comprobaciones que podrían alterar resultados (consulta vacía, estado corrupto, JSON inválido), usar una copia aparte: un `config.json` que apunte a `data/prueba/` y, para el JSON inválido, un workflow de prueba con los nodos Webhook y Respond to Webhook.

Como Gemini puede variar entre ejecuciones, la evaluación compara hechos, fuentes y la política de derivación, no textos idénticos.

## Limitaciones conocidas

Limitaciones del diseño, ya conocidas:

- **Solo responde con la base de conocimiento.** Si un dato no está escrito ahí (por ejemplo, pagos en cuotas, cursos presenciales en enero de 2027, becas o cupos reservados por inclusión), la consulta se deriva. Lo mismo pasa con trámites que el Centro no gestiona, como validar un título extranjero, aunque la respuesta parezca obvia.
- **Python comprueba el formato, no la verdad.** Valida que la respuesta tenga los seis campos, valores permitidos y fuentes válidas, pero no puede saber si la fuente citada respalda realmente lo que dice la respuesta. Eso se revisa a mano en las pruebas.
- **Gemini puede equivocarse o variar.** La misma consulta puede recibir respuestas algo distintas en ejecuciones diferentes, o una categoría discutible cuando trata varios temas. El equipo decidió que, en esos casos, la categoría principal es la del tema de la primera pregunta (ver la decisión 2 del [diseño](docs/diseno.md)).
- **Cuota gratuita de Gemini.** Si se envían muchas consultas seguidas puede aparecer un error de cuota. Queda como `error` y se reintenta en la siguiente ejecución.
- **Reintento acotado.** Cada consulta en `error` se reintenta una vez por ejecución, no en un ciclo sin fin. El reintento automático del nodo de Gemini (*Retry On Fail*) queda desactivado a propósito: `processor.py` ya reintenta las consultas en `error`, y así no se duplican los reintentos ni se consume cuota de más.
- **Ejecución a demanda.** El programa procesa la carpeta cuando se lo ejecuta; no vigila nuevas consultas de forma permanente.
- **Solo datos sintéticos y entorno local.** No está preparado para datos personales reales ni para publicarse en Internet. Con datos reales habría que resolver consentimiento, privacidad y qué se envía a un servicio externo.
- **Las respuestas `resolved` deberían revisarse.** Es un prototipo: no reemplaza a una persona del equipo administrativo.

Limitaciones observadas en las pruebas:

- **Dependencia de un servicio externo.** El 8/12, con el sistema completo, Gemini respondió «Service unavailable» (503) a todas las consultas: los servidores de Google estaban saturados. El sistema se comportó como se esperaba (cada consulta quedó en `error` con su motivo y se reintenta en la siguiente ejecución), pero mientras Gemini no responde ninguna consulta se resuelve ni se deriva. No se cambia de modelo porque la consigna fija `gemini-3.5-flash-lite`.
- **Tomar la falta de información como un «no».** En la línea de base, 14 de las 16 consultas coincidieron en estado con lo esperado (contando la `consulta_005`, que se resolvió al reintentar). Las dos que no coinciden son la `consulta_009` y la `consulta_011`: preguntan por cursos presenciales en enero de 2027, de los que no hay información publicada, y el sistema las marcó como `resolved` informando que no hay datos, cuando correspondía derivarlas. Es la candidata para la mejora, y con la v2 las dos se derivan (ver abajo).
- **Categorías discutibles.** En `consulta_002`, `consulta_007` y `consulta_013` la categoría no coincide con la esperada, sin cambiar el estado. En algunas respuestas el sistema cita una fuente de más o da un motivo que mezcla temas (por ejemplo, la `consulta_013` sobre becas menciona el asesoramiento migratorio).
- **Resultados después de la mejora (v2, 10/12).** Con la regla 5 reescrita, 15 de las 16 consultas coinciden en estado con lo esperado y no hubo ningún error técnico. La 009 y la 011 se derivan. La `consulta_014` (convenios con empresas, un tema que la base reserva a una persona) pasó a `resolved` con «se resuelven manualmente»: un efecto no buscado del cambio o una variación de Gemini, que no tiene la temperatura fijada. Las categorías distintas de las esperadas pasan de 3 a 5 (se suman la 009 y la 016). Detalle en `docs/pruebas.md`. Si se conserva la v2: **[A decidir]**
- **Variación entre ejecuciones.** La temperatura de Gemini no está fijada en el workflow, así que una sola ejecución por versión no alcanza para afirmar que un cambio es estable. La `consulta_014` se repite sola con la v2 para distinguir si es una regresión o una variación: **[A completar]**

El análisis completo de riesgos y medidas está en [docs/ia_responsable.md](docs/ia_responsable.md).

## Seguridad

- No se suben claves, credenciales exportadas, `config.json`, `data/state.json` ni copias del volumen de n8n (ver `.gitignore`).
- La clave de Gemini vive solo en la credencial de n8n. Antes de entregar se revisa que `workflow.json` no la contenga.
- Solo se usan datos sintéticos.

## Uso de IA en el desarrollo

El equipo usó herramientas de IA (Claude, ChatGPT, Gemini y Gemini Notebook) para organizar el trabajo y redactar borradores. Cada uso, cómo se verificó y qué se corrigió o descartó se registra en la [bitácora](docs/bitacora.md). Este README se redactó con ayuda de Claude a partir de la consigna, el starter y los documentos de `docs/`. En la revisión cruzada de `processor.py`, Claude contrastó el código con la especificación técnica y la integrante que revisaba comprobó la lista de observaciones antes de pasarla. Uso de IA para escribir el código y el workflow: **[A completar]**

## Documentación

- [Diseño y decisiones](docs/diseno.md)
- [Bitácora](docs/bitacora.md)
- [Pruebas](docs/pruebas.md)
- [Uso responsable de IA](docs/ia_responsable.md)
- [Presentación y demostración](presentacion/README.md)
- [Guía de inicio](guia_de_inicio.md) y [especificación técnica](especificacion_tecnica.md) del starter
