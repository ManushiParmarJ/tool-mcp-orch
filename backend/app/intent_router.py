from openai import AzureOpenAI

from app.config import ( azure_openai_endpoint,azure_openai_key,azure_openai_api,azure_openai_deployment)

llm = AzureOpenAI(
    azure_endpoint=azure_openai_endpoint,
    api_key=azure_openai_key,
    api_version=azure_openai_api
)


def detect_intent(user_query):
    response = llm.responses.create(
        model=azure_openai_deployment,
        input=[
               {
                "role": "system",
                "content": """
                You are an intent classification system.

                Classify the user's query into exactly one category:

                1. task_management
                   - Add tasks
                   - View tasks
                   - Complete tasks
                   - Delete tasks

                2. research
                   - Add notes
                   - Search notes
                   - Retrieve saved information
                   - Summarize saved notes

                3. general
                   - General questions
                   - Greetings
                   - Unrelated queries

                Return ONLY the category name.
                Do not explain your decision.
                """
            },
            {
                "role":"user",
                "content":user_query
            }
        ]
    )
    intent = response.output_text.strip().lower()

    allowed_intents = {
        "task_management",
        "research",
        "general"
    }

    if intent not in allowed_intents:
        return "general"

    return intent