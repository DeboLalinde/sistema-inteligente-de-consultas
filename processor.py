"""Procesador de consultas del Centro Horizonte.

Recorrido previsto:
    1. Leer config.json (copia local de config.example.json).
    2. Cargar el estado (data/state.json). Si está corrupto, error visible
       y NO sobrescribirlo.
    3. Para cada inbox/consulta_*.txt pendiente o en "error":
       enviar {"id", "question"} a n8n con call_n8n.
    4. Validar la respuesta contra el contrato (6 campos).
    5. Guardar el resultado (resolved / needs_review / error) en el estado.
"""


#!/usr/bin/env python3

from http_client import WebhookError, call_n8n

import json

# Funcion desarrollada
def load_config(path="config.json"):
    """Lee la configuración local (webhook_url, inbox_dir, state_file)."""
    try:
        with open(path, "r", encoding="UTF-8") as file:
            config = json.load(file)

    except FileNotFoundError:
        print("Error: no se encontró el archivo de configuración.")
        raise

    except json.JSONDecodeError:
        print("Error: el contenido del archivo no es un JSON válido.")
        raise

    if not isinstance(config, dict):
        raise ValueError("Error: la configuración debe ser un diccionario JSON.")

    required_keys = ["webhook_url", "inbox_dir", "state_file"]

    for key in required_keys:
        if key not in config or not isinstance(config[key], str) or not config[key].strip():
            raise ValueError("Configuración incompleta o inválida: {}".format(key))

    return config
    

#Funcion desarrollada
def load_state(state_file):
    """Devuelve el diccionario de resultados indexado por id."""
    try:
        with open(state_file, "r", encoding="UTF-8") as file:
            state = json.load(file)

        if not isinstance(state, dict):
            raise ValueError("Error: el estado debe ser un diccionario JSON.")

        return state

    except FileNotFoundError:
        print("No existe el archivo de estado. Se inicia uno nuevo.")
        return {}

    except json.JSONDecodeError:
        print("Error: el archivo de estado está corrupto.")
        raise


#Funcion desarrollada
def save_state(state, state_file):
    """Guarda el diccionario de resultados como JSON en UTF-8."""
    with open(state_file, "w", encoding="UTF-8") as file:
        json.dump(state, file, ensure_ascii=False, indent=4)
    

#Funcion desarrollada a revisar
def list_pending(inbox_dir, state):
    """Devuelve las consultas a procesar: nuevas o con estado "error"."""
    pending = []

    inbox = Path(inbox_dir)
    files = list(inbox.glob("*.txt"))

    for file_path in files:
        query_id = file_path.stem

        if query_id not in state:
            pending.append(query_id)

        elif state[query_id]["status"] == "error":
            pending.append(query_id)

    return pending


def validate_response(response, query_id):
    """Comprueba el contrato: id, category, status, answer, reason, sources."""


    # 1. Comprobar que la respuesta sea un diccionario.
    if not isinstance(response, dict):
        raise ValueError("La respuesta no es un diccionario.")

    # 2. Comprobar que tenga los seis campos obligatorios.
    required_fields = [
        "id", "category", "status", "answer", "reason", "sources"
    ]

    for field in required_fields:
        if field not in response:
            raise ValueError("Falta un campo obligatorio: {}".format(field))

    # Comprobar que no tenga campos adicionales.
    if len(response) != len(required_fields):
        raise ValueError("La respuesta contiene campos adicionales.")

    # 3. Comprobar el ID.
    if not isinstance(response["id"], str):
        raise ValueError("El ID debe ser un texto.")

    if response["id"] != query_id:
        raise ValueError("El ID recibido no coincide con el ID enviado.")

    # 4. Comprobar la categoría.
    valid_categories = [
        "institucion", "cursos", "inscripciones", "horarios",
        "calendario", "certificaciones", "fuera_de_alcance"
    ]

    if not isinstance(response["category"], str):
        raise ValueError("La categoría debe ser un texto.")

    if response["category"] not in valid_categories:
        raise ValueError("Categoría inválida.")

    # 5. Comprobar el estado.
    valid_status = ["resolved", "needs_review"]

    if response["status"] not in valid_status:
        raise ValueError("Estado inválido.")

    # 6. Comprobar answer y reason según el estado.
    if response["status"] == "resolved":
        if not isinstance(response["answer"], str) or not response["answer"].strip():
            raise ValueError("La respuesta resuelta debe tener un texto.")

        if response["reason"] is not None:
            raise ValueError("Una consulta resuelta no debe tener reason.")

    elif response["status"] == "needs_review":
        if response["answer"] is not None:
            raise ValueError("Una consulta pendiente de revisión no debe tener answer.")

        if not isinstance(response["reason"], str) or not response["reason"].strip():
            raise ValueError("La consulta necesita una razón para la revisión.")

    # 7. Comprobar las fuentes.
    valid_sources = [
        "institucion", "cursos", "inscripciones",
        "calendario", "certificaciones"
    ]

    sources = response["sources"]

    if not isinstance(sources, list):
        raise ValueError("Sources debe ser una lista.")

    for source in sources:
        if not isinstance(source, str):
            raise ValueError("Cada fuente debe ser un texto.")

        if source not in valid_sources:
            raise ValueError("Fuente inválida: {}".format(source))

    if len(sources) != len(set(sources)):
        raise ValueError("Sources contiene elementos repetidos.")

    if response["status"] == "resolved" and not sources:
        raise ValueError("Una consulta resuelta debe tener al menos una fuente.")

    return response

#Funcion desarrollada
def process_query(query_id, question, webhook_url):
    """Envía una consulta a n8n y devuelve el resultado o un registro de error."""


    # Comprobar que la pregunta no esté vacía.
    if not isinstance(question, str) or not question.strip():
        return {
            "id": query_id,
            "status": "error",
            "reason": "La consulta está vacía o no es un texto válido."
        }

    # Preparar los datos que se enviarán a n8n.
    payload = {
        "id": query_id,
        "question": question
    }

    try:
        # Enviar la consulta.
        response = call_n8n(webhook_url, payload)

        # Validar que la respuesta cumpla el contrato.
        response = validate_response(response, query_id)

        return response

    except (WebhookError, ValueError) as error:
        return {
            "id": query_id,
            "status": "error",
            "reason": str(error)
        }

#Funcion desarrollada
def main():
    """Coordina el procesamiento de las consultas."""

    try:
        # 1. Cargar configuración.
        config = load_config()

        # 2. Cargar el estado anterior.
        state = load_state(config["state_file"])

    except (FileNotFoundError, ValueError, json.JSONDecodeError) as error:
        print("Error al iniciar el procesador: {}".format(error))
        return

    # 3. Buscar consultas pendientes.
    pending = list_pending(config["inbox_dir"], state)

    if not pending:
        print("No hay consultas pendientes.")
        return

    # 4. Procesar cada consulta.
    for query_id in pending:
        query_file = Path(config["inbox_dir"]) / "{}.txt".format(query_id)

        try:
            with open(query_file, "r", encoding="UTF-8") as file:
                question = file.read()

            result = process_query(
                query_id,
                question,
                config["webhook_url"]
            )

        except OSError as error:
            result = {
                "id": query_id,
                "status": "error",
                "reason": "No se pudo leer el archivo: {}".format(error)
            }

        # 5. Actualizar el estado y guardar el resultado.
        state[query_id] = result

        try:
            save_state(state, config["state_file"])
        except OSError as error:
            print("Error al guardar el estado: {}".format(error))
            return

        print("Consulta {}: {}".format(query_id, result["status"]))




if __name__ == "__main__":
    main()
