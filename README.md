# Sistema inteligente de gestión de consultas · Centro Horizonte

Proyecto final integrador de la Certificación Construyendo con IA (Google + UTEC).

> **Estado:** en desarrollo (versión del 3 de diciembre de 2026). Las marcas indican qué falta:
>
> - **[A completar]**: depende de algo que todavía no existe (el procesador, el workflow, las pruebas o la reunión del equipo).
> - **[A confirmar]**: ya está escrito, pero hay que comprobarlo con el sistema funcionando y corregirlo si no coincide.
>
> Antes de entregar no debe quedar ninguna marca, y todos los comandos de este README deben estar probados desde una copia limpia del repositorio.

## Equipo

| Integrante | Bloque principal |
|---|---|
| **[A completar]** | A · Procesador Python |
| **[A completar]** | B · Workflow n8n y Gemini |
| **[A completar]** | C · Pruebas y documentación |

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
8. Al terminar, muestra un resumen de cuántas consultas quedaron en cada estado. **[A confirmar]** con la salida real del programa.

Ejemplo de respuesta para `consulta_006` («¿Cómo puedo contactar al área administrativa?»). **[A completar]** reemplazarlo por una respuesta real del sistema:

```json
{
  "id": "consulta_006",
  "category": "institucion",
  "status": "resolved",
  "answer": "La atención administrativa se realiza exclusivamente por correo electrónico a consultas@centrohorizonte.example.",
  "reason": null,
  "sources": ["institucion"]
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
| `processor.py` | Programa principal en Python | Esqueleto, sin implementar **[A completar]** |
| `http_client.py` | Envío HTTP hacia n8n (`call_n8n`, provisto por el starter) | Listo |
| `workflow.json` | Workflow de n8n exportado, con el prompt | Vacío: se reemplaza al exportar desde n8n **[A completar]** |
| `compose.yaml` | n8n 2.46.5 local en Docker | Listo (starter) |
| `config.example.json` | Configuración de ejemplo, sin claves | Listo (starter) |
| `knowledge/knowledge_base.md` | Base de conocimiento sintética | Listo (starter) |
| `inbox/consulta_*.txt` | Doce consultas públicas | Listo (starter) |
| `data/` | Archivo de estado local (no se sube al repositorio) | Listo |
| `docs/diseno.md` | Diseño y decisiones | Borrador |
| `docs/bitacora.md` | Bitácora del equipo | En curso |
| `docs/pruebas.md` | Registro de pruebas | Plantilla |
| `docs/ia_responsable.md` | Uso responsable de IA y análisis de riesgos | Borrador |
| `presentacion/README.md` | Presentación y guion de la demostración | Borrador |
| `guia_de_inicio.md`, `especificacion_tecnica.md`, `criterios_evaluacion.md` | Material de referencia del starter | Referencia |

## Requisitos

- Docker Desktop (o Docker con Compose v2) iniciado.
- Python 3.11 o posterior. Solo se usa la biblioteca estándar, así que no hay que instalar paquetes. Para comprobar la versión: `python --version` (Windows) o `python3 --version` (Linux, macOS, WSL).
- Una clave gratuita de Gemini API, de [Google AI Studio](https://aistudio.google.com/apikey). Modelo: `gemini-3.5-flash-lite`.
- Conexión a Internet.

En Windows, usar PowerShell.

## Cómo ejecutarlo desde una copia limpia

> **[A confirmar]** Los pasos 1 a 3 siguen la [guía de inicio](guia_de_inicio.md) del starter. Los pasos 4 a 8 se comprueban cuando estén `processor.py` y `workflow.json`, siguiéndolos al pie de la letra en una carpeta nueva.

1. Clonar el repositorio y abrir una terminal en su carpeta. **[A completar]** comando `git clone` con la URL del repositorio.

2. Iniciar n8n y comprobar que está funcionando:

   ```text
   docker compose up -d --wait
   docker compose ps
   docker compose exec n8n n8n --version
   docker compose exec n8n ls -l /files/knowledge/knowledge_base.md
   ```

   El tercer comando debe mostrar `2.46.5` y el cuarto debe encontrar el archivo de la base de conocimiento.

3. Abrir <http://localhost:5678>, crear la cuenta local de n8n (no es la cuenta de Google) y agregar una credencial de **Google Gemini** con la clave propia. La clave queda guardada solo dentro de n8n: no se escribe en el código, el prompt, la configuración ni las capturas.

4. Importar `workflow.json` desde el menú de n8n (*Import from File*), seleccionar la credencial en el nodo de Gemini y publicar (activar) el workflow. **[A confirmar]** nombres exactos de los menús en n8n 2.46.5.

5. Comprobar que la ruta del nodo Webhook coincide con la de `config.example.json` (`http://127.0.0.1:5678/webhook/consultas`). Se usa la URL de **producción** (`/webhook/`), no la de prueba (`/webhook-test/`), que solo funciona mientras el editor está escuchando. **[A confirmar]** con el workflow real.

6. Crear la configuración local a partir del ejemplo:

   ```text
   copy config.example.json config.json      (Windows, PowerShell)
   cp config.example.json config.json        (Linux, macOS, WSL)
   ```

7. Ejecutar el procesador:

   ```text
   python processor.py      (Windows)
   python3 processor.py     (Linux, macOS, WSL)
   ```

8. Ver los resultados en `data/state.json`. **[A completar]** ejemplo de la salida que muestra la terminal.

### Volver a ejecutar

- Si se ejecuta de nuevo, el programa **no reenvía** las consultas que ya están en `resolved` o `needs_review`. Solo reintenta las que quedaron en `error`.
- Para procesar todo desde cero (por ejemplo, para la comparación antes/después), se borra o se renombra `data/state.json` antes de ejecutar. **[A confirmar]** cuando el procesador esté implementado.
- Para una consulta nueva se crea un archivo con un identificador nuevo (por ejemplo, `inbox/consulta_013.txt`). No se cambia el texto de una consulta ya finalizada.

### Detener n8n

```text
docker compose stop
```

Para retomarlo: `docker compose up -d --wait`. No usar `docker compose down -v`, porque borra el volumen con la cuenta, las credenciales y los workflows.

### Si algo falla

| Síntoma | Qué revisar |
|---|---|
| n8n no inicia | Que Docker esté abierto. Ver los mensajes con `docker compose logs --tail 100 n8n` |
| Las consultas quedan en `error` con «No se pudo leer la respuesta del Webhook» | Que n8n esté iniciado y el workflow publicado |
| `error` con «HTTP 404» | Que la URL de `config.json` sea la de producción y coincida con la ruta del Webhook |
| `error` por cuota o tiempo agotado | Límites de la capa gratuita de Gemini. Esperar y volver a ejecutar: solo se reintentan las que fallaron |
| El programa se detiene diciendo que el estado está dañado | `data/state.json` no es un JSON válido. El programa no lo sobrescribe a propósito: revisarlo o renombrarlo |

**[A confirmar]** los mensajes exactos cuando el procesador esté implementado. Si el puerto 5678 está ocupado, consultar al mentor antes de cambiarlo.

## Cómo reproducir las pruebas

El registro completo está en [docs/pruebas.md](docs/pruebas.md): para cada caso, el resultado esperado (escrito **antes** de ejecutar), el resultado observado, las fuentes y la conclusión.

### Qué se prueba

- **Las 12 consultas públicas** de `inbox/`.
- **Al menos tres casos propios**. **[A completar]** cuáles (por ejemplo, una consulta con errores de escritura, una fuera de alcance y una consulta vacía) y en qué archivos están.
- **Comprobaciones técnicas**: n8n detenido, consulta vacía, estado dañado, respuesta que no cumple el contrato y que no se reprocesen las consultas finalizadas. **[A completar]** lista definitiva.
- **Comparación de una mejora**: se repite el conjunto público completo antes y después de un cambio. **[A completar]** qué se cambió y el resultado.

### Pasos para repetirlas

**[A completar]** cuando el sistema funcione. Borrador previsto:

1. Seguir «Cómo ejecutarlo desde una copia limpia» hasta el paso 6.
2. Empezar desde un estado vacío (sin `data/state.json`).
3. Ejecutar `processor.py` y comparar `data/state.json` con la columna de esperados de `docs/pruebas.md`.
4. Para el fallo técnico: detener n8n (`docker compose stop`), ejecutar el procesador y comprobar que las consultas quedan en `error`; iniciarlo (`docker compose up -d --wait`), volver a ejecutar y comprobar que solo se reintentan esas.
5. Ejecutar otra vez sin cambios y comprobar que no se envía ninguna consulta finalizada.

Como Gemini puede variar entre ejecuciones, la evaluación compara hechos, fuentes y la política de derivación, no textos idénticos.

## Limitaciones conocidas

Limitaciones del diseño, ya conocidas:

- **Solo responde con la base de conocimiento.** Si un dato no está escrito ahí (por ejemplo, pagos en cuotas o cursos presenciales en enero de 2027), la consulta se deriva aunque la respuesta parezca obvia.
- **Python comprueba el formato, no la verdad.** Valida que la respuesta tenga los seis campos, valores permitidos y fuentes válidas, pero no puede saber si la fuente citada respalda realmente lo que dice la respuesta. Eso se revisa a mano en las pruebas.
- **Gemini puede equivocarse o variar.** La misma consulta puede recibir respuestas algo distintas en ejecuciones diferentes, o una categoría discutible cuando trata varios temas.
- **Cuota gratuita de Gemini.** Si se envían muchas consultas seguidas puede aparecer un error de cuota. Queda como `error` y se reintenta en la siguiente ejecución.
- **Reintento acotado.** Cada consulta en `error` se reintenta una vez por ejecución, no en un ciclo sin fin. **[A completar]** si hay un tope total de intentos.
- **Ejecución a demanda.** El programa procesa la carpeta cuando se lo ejecuta; no vigila nuevas consultas de forma permanente.
- **Solo datos sintéticos y entorno local.** No está preparado para datos personales reales ni para publicarse en Internet. Con datos reales habría que resolver consentimiento, privacidad y qué se envía a un servicio externo.
- **Las respuestas `resolved` deberían revisarse.** Es un prototipo: no reemplaza a una persona del equipo administrativo.

Limitaciones observadas en las pruebas: **[A completar]** con los casos de `docs/pruebas.md` en los que el sistema falló o derivó de más.

El análisis completo de riesgos y medidas está en [docs/ia_responsable.md](docs/ia_responsable.md).

## Seguridad

- No se suben claves, credenciales exportadas, `config.json`, `data/state.json` ni copias del volumen de n8n (ver `.gitignore`).
- La clave de Gemini vive solo en la credencial de n8n. Antes de entregar se revisa que `workflow.json` no la contenga.
- Solo se usan datos sintéticos.

## Uso de IA en el desarrollo

El equipo usó herramientas de IA (Claude y Gemini) para organizar el trabajo y redactar borradores. Cada uso, cómo se verificó y qué se corrigió o descartó se registra en la [bitácora](docs/bitacora.md). Este README se redactó con ayuda de Claude a partir de la consigna, el starter y los documentos de `docs/`, y el equipo lo revisa y lo completa. **[A completar]** uso de IA para el código y el workflow.

## Documentación

- [Diseño y decisiones](docs/diseno.md)
- [Bitácora](docs/bitacora.md)
- [Pruebas](docs/pruebas.md)
- [Uso responsable de IA](docs/ia_responsable.md)
- [Presentación y demostración](presentacion/README.md)
- [Guía de inicio](guia_de_inicio.md) y [especificación técnica](especificacion_tecnica.md) del starter

---

## Pendientes de este README (borrar esta sección antes de entregar)

| Qué falta | Depende de | Bloque que lo aporta |
|---|---|---|
| Nombres de las integrantes | Reunión del 3/12 | Las tres |
| URL del repositorio para `git clone` | Crear el repositorio en GitHub | Las tres |
| Comprobar los pasos 4 y 5 (importar, credencial, publicar, URL del Webhook) | `workflow.json` exportado | B |
| Salida real del programa, mensajes de error y cómo empezar desde cero | `processor.py` implementado | A |
| Ejemplo de respuesta real | Primera ejecución completa | A y B |
| Casos propios, comprobaciones técnicas y pasos exactos de las pruebas | `docs/pruebas.md` completo | C |
| Mejora evaluada y limitaciones observadas | Comparación antes/después (Tarea 5) | Las tres |
| Prueba final desde una copia limpia, siguiendo el README tal cual | Todo lo anterior | Una integrante que no haya armado esa parte |
