# Presentación y demostración

## Presentación

- Enlace a la presentación: https://docs.google.com/presentation/d/1Nf9Lxmq5ISqS0J6fgp0JmfCjQFruSDIZ/edit?usp=sharing
- Contenido: el problema, el recorrido de una consulta, cómo se organizó el trabajo, el procesador Python, el workflow de n8n con Gemini, la demostración, los resultados de las pruebas, la mejora evaluada (v2), las limitaciones y el uso responsable de IA.
- Duración: 8 minutos en total, incluida la demostración en video, con la participación de las tres integrantes.

## Demostración

La demostración muestra las tres situaciones que pide la consigna en una sola secuencia de tres ejecuciones, con el workflow v2 publicado:

| Momento | Qué se muestra | Consulta o condición | Resultado esperado |
|---|---|---|---|
| 1 | Una consulta resuelta con información respaldada | `consulta_006` · ¿Cómo puedo contactar al área administrativa? | `resolved`, categoría `institucion`, fuente `institucion` |
| 2 | Una consulta derivada a revisión humana | `consulta_012` · ¿Cuánto dura el curso? | `needs_review`, `answer` null y un `reason` que explica que la consulta es ambigua porque no dice a qué curso se refiere |
| 3 | Un fallo técnico y su recuperación | `consulta_004` con n8n detenido; después se vuelve a iniciar n8n | Primero `error` con el motivo de conexión; en la ejecución siguiente, `resolved` |

En la presentación, la demostración se muestra en un video, con el sistema ejecutándose y sus respuestas: [video de la demostración](https://drive.google.com/file/d/10HVmMe1rL3u4_6omHPbJzsxeh7B6EzIT/view?usp=sharing) (2:38). Sigue estas instrucciones con `data/demo/` y muestra las tres situaciones: la `consulta_006` resuelta, la `consulta_012` derivada por ambigua y la `consulta_004` en `error` con n8n detenido y `resolved` en la ejecución siguiente, después de `docker compose up -d --wait`. Como complemento, hay un [video de la corrida completa](https://drive.google.com/file/d/1fNTCrb5g7c23qdYgSmXYTkx1uTV8XgrD/view?usp=sharing) de las 16 consultas de `inbox/` con el workflow v2, desde un estado vacío, y un [video del reintento](https://drive.google.com/file/d/1evvxaucZ23B0a714Qg5QZKKLxB1Hykfm/view?usp=sharing) de las dos que quedaron en `error` (la 012 pasó a `needs_review` y la 014 a `resolved`). Con los pasos de abajo se puede repetir la demostración en vivo si se pide.

Se usa una carpeta aparte (`data/demo/`), para que la demostración empiece desde un estado vacío sin modificar `inbox/` ni `data/state.json`. La carpeta `data/` no se sube al repositorio.

### Preparación

Con Python 3.11 o posterior (comprobar con `py --version`), n8n iniciado, el workflow v2 publicado y `config.json` creado (pasos 1 a 6 de «Cómo ejecutarlo desde una copia limpia» en el [README](../README.md)), en PowerShell desde la carpeta principal del repositorio:

```powershell
New-Item -ItemType Directory -Force data\demo\inbox
Copy-Item inbox\consulta_006.txt, inbox\consulta_012.txt data\demo\inbox\
```

En `config.json`, cambiar estas dos líneas y dejar igual la URL:

```json
"inbox_dir": "data/demo/inbox",
"state_file": "data/demo/state.json"
```

`data/demo/state.json` no debe existir al empezar.

### Momento 1 y 2 · Consulta resuelta y consulta derivada

```powershell
py processor.py
```

Salida esperada:

```text
No existe el archivo de estado. Se inicia uno nuevo.
Consulta consulta_006: resolved
Consulta consulta_012: needs_review
```

En `data/demo/state.json` se muestran los dos registros:

- `consulta_006`: `status` `resolved`, la respuesta con el correo consultas@centrohorizonte.example, `reason` null y `sources` `["institucion"]`. Se compara con la sección «institucion» de `knowledge/knowledge_base.md`.
- `consulta_012`: `status` `needs_review`, categoría `cursos`, `answer` null y un `reason` que indica que la consulta es ambigua porque no dice a cuál de los cursos se refiere (Programación Inicial, Herramientas Digitales o Seguridad Digital Cotidiana). Se compara con su resultado esperado en `docs/pruebas.md`.

### Momento 3 · Fallo técnico y recuperación

1. Detener n8n y agregar una consulta nueva:

   ```powershell
   docker compose stop
   Copy-Item inbox\consulta_004.txt data\demo\inbox\
   py processor.py
   ```

   Salida esperada: solo `Consulta consulta_004: error`. La 006 y la 012 no se vuelven a enviar porque ya están finalizadas. En el estado, `consulta_004` tiene `status` `error` y un `reason` que empieza con «No se pudo leer la respuesta del Webhook» (en Windows incluye `WinError 10061`). Los registros de la 006 y la 012 no cambian.

2. Iniciar n8n y volver a ejecutar:

   ```powershell
   docker compose up -d --wait
   py processor.py
   ```

   Salida esperada: `Consulta consulta_004: resolved`. Solo se reintenta la consulta que estaba en `error`.

3. Ejecutar una vez más:

   ```powershell
   py processor.py
   ```

   Salida esperada: `No hay consultas pendientes.`

### Si algo no sale como se espera

| Situación | Qué hacer |
|---|---|
| La 004 vuelve a quedar en `error` justo después de iniciar n8n | n8n puede tardar unos segundos más en atender el Webhook. Ejecutar `py processor.py` otra vez: se reintenta solo esa consulta |
| Una consulta queda en `error` con «El Webhook devolvió HTTP 500» con n8n iniciado | Fallo pasajero de Gemini, ya observado en las pruebas. Ejecutar `py processor.py` otra vez |
| La 012 queda en `error` o da un estado distinto del esperado | Si es `error` (por ejemplo, «El Webhook devolvió HTTP 500»), ejecutar `py processor.py` otra vez: se reintenta solo esa consulta. Si da otro estado, mostrar el resultado tal como salió y su fila en `docs/pruebas.md`. Como alternativa de consulta derivada se puede usar la `consulta_011` (¿Habrá cursos presenciales durante enero de 2027?) |

### Al terminar

Volver a la configuración normal:

```powershell
Copy-Item config.example.json config.json
```
