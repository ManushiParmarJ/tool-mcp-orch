from pathlib import Path
from app.mcp_client import run_agent_session
from app.agent import run_agent
from app.intent_router import detect_intent

SKILLS_DIR = Path(__file__).parent / "skills"


def load_skill(skill_name):

    skill_path = SKILLS_DIR / skill_name

    return skill_path.read_text(encoding="utf-8")


async def orchestrate(user_query):

    # Step 1: Detect user intent
    intent = detect_intent(user_query)

    print(f"Detected Intent: {intent}")

    # Step 2: Select corresponding skill
    skill_mapping = {
        "task_management": "task_management.md",
        "research": "research.md"
    }

    # Step 3: Handle general queries
    if intent == "general":
        return "I can help you manage tasks and research saved notes."

    skill_name = skill_mapping[intent]

    # Step 4: Load skill instructions
    system_prompt = load_skill(skill_name)

    # Step 5: Execute agent through MCP
    async def agent_callback(
        session,
        available_tools,
        query,
        prompt
    ):
        return await run_agent(
            session,
            available_tools,
            query,
            prompt
        )

    response = await run_agent_session(
        user_query,
        system_prompt,
        agent_callback
    )

    return response


# def select_skill(query):
#     query= query.lower()

#     research_keywords=[
#         "note", "notes", "search", "research", "find"
#     ]
#     if any(word in query for word in research_keywords):
#         return "research.md"

#     return "task_management.md"

# # Step 1: Select skill
# skill_name = select_skill(user_query)

# # Step 2: Load skill instructions
# system_prompt = load_skill(skill_name)

# # Step 3: Connect MCP and execute agent
# async def agent_callback(
#     session,
#     available_tools,
#     query,
#     prompt
# ):
#     return await run_agent(
#         session,
#         available_tools,
#         query,
#         prompt
#     )

# response = await run_agent_session(
#     user_query,
#     system_prompt,
#     agent_callback
# )

# return response