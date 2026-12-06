"""Procesador de consultas del Centro Horizonte.

ESQUELETO: todavía no está implementado. Cada función describe lo que
tiene que hacer según especificacion_tecnica.md. Solo biblioteca estándar.

Recorrido previsto:
    1. Leer config.json (copia local de config.example.json).
    2. Cargar el estado (data/state.json). Si está corrupto, error visible
       y NO sobrescribirlo.
    3. Para cada inbox/consulta_*.txt pendiente o en "error":
       enviar {"id", "question"} a n8n con call_n8n.
    4. Validar la respuesta contra el contrato (6 campos).
    5. Guardar el resultado (resolved / needs_review / error) en el estado.
"""

"""from http_client import WebhookError, call_n8n  # noqa: F401  (se usará al implementar)"""

#!/usr/bin/env python3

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
    


def list_pending(inbox_dir, state):
    """Devuelve las consultas a procesar: nuevas o con estado "error".

    No reenvía las que ya están en "resolved" o "needs_review".
    """
    # TODO
    raise NotImplementedError


def validate_response(response, query_id):
    """Comprueba el contrato: id, category, status, answer, reason, sources."""
    # TODO
    raise NotImplementedError


def process_query(query_id, question, webhook_url):
    """Envía una consulta a n8n y devuelve el resultado o un registro de error."""
    # TODO
    raise NotImplementedError


def main():
    print("processor.py todavía es un esqueleto: falta implementarlo.")


if __name__ == "__main__":
    main()
