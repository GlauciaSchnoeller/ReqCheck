import requests

from .config import BACKEND_URL


def ask_question(question, project_id):
    url = f"{BACKEND_URL}/requirements/question/"
    try:
        response = requests.post(url, json={"question": question, "project_id": project_id})
        if response.status_code == 200:
            return response.json().get("response", "No response.")
        return f"Error: {response.status_code}"
    except requests.exceptions.RequestException as e:
        return f"Connection error: {e}"


def ask_question_chat(chat_state, question, project_id):
    if question.strip() == "":
        return chat_state, ""

    answer = ask_question(question, project_id)

    chat_state.append((question, answer))
    return chat_state, ""
