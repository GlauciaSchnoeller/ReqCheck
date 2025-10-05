import requests

from rag_engine.api_service.settings import OLLAMA_URL
from rag_engine.business_visions.models import PDFChunk
from rag_engine.requirements.models import Requirement


def ask_question(prompt: str, project_id: str = None):
    """
    Asks a question about the requirements or the project.
    If project_id is provided, provides project context (requirements and business vision).
    Returns a dictionary with the model's response.
    """
    try:
        # Project context
        # TODO save the history
        project_context = ""
        if project_id:
            requirements = Requirement.objects.filter(project_id=project_id)
            req_context = "\n\n".join(r.text for r in requirements)

            business_chunks = PDFChunk.objects.filter(business_vision__project_id=project_id)
            bv_context = "\n\n".join(c.chunk_text for c in business_chunks)

            project_context = (
                f"Project Requirements:\n{req_context}\n\nBusiness Vision:\n{bv_context}"
            )

        full_prompt = f"""
        You are a requirements analyst assistant.

        Answer the following user question clearly and concisely.

        {project_context}

        User Question:
        "{prompt}"

        Return the answer as plain text.
        """

        response = requests.post(
            f"{OLLAMA_URL}/api/generate",
            json={"model": "llama3", "prompt": full_prompt, "stream": False},
            timeout=300,
        )

        data = response.json()
        return data.get("response", "No response from model.")

    except requests.RequestException as e:
        return f"Error querying model: {e}"
