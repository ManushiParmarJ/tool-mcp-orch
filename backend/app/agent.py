import json
from app.config import azure_openai_endpoint,azure_openai_key,azure_openai_api,azure_openai_deployment
from openai import AzureOpenAI



llm = AzureOpenAI(
    azure_endpoint=azure_openai_endpoint,
    api_key=azure_openai_key,
    api_version=azure_openai_api
)

MODEL = azure_openai_deployment


def convert_mcp_tools(mcp_tools):

    tools = []

    for tool in mcp_tools.tools:

        tools.append({
            "type": "function",
            "name": tool.name,
            "description": tool.description or "",
            "parameters": tool.inputSchema
        })

    return tools


async def run_agent(
    session,
    available_tools,
    user_query,
    system_prompt
):

    tools = convert_mcp_tools(available_tools)

    input_items = [
        {
            "role": "system",
            "content": system_prompt
        },
        {
            "role": "user",
            "content": user_query
        }
    ]

    # Allow multiple tool calls in one workflow
    for _ in range(5):

        response = llm.responses.create(
            model=MODEL,
            input=input_items,
            tools=tools,
            tool_choice="auto"
        )

        input_items.extend(
            item.model_dump(exclude_none=True)
            for item in response.output
        )

        # No more tool calls: return final response
        tool_calls = [
            item for item in response.output
            if item.type == "function_call"
        ]
        if not tool_calls:
            return response.output_text or "No response generated."

        # Execute every requested tool
        for tool_call in tool_calls:

            tool_name = tool_call.name

            arguments = json.loads(
                tool_call.arguments
            )

            result = await session.call_tool(
                tool_name,
                arguments=arguments
            )

            tool_output = "\n".join(
                block.text
                for block in result.content
                if hasattr(block, "text")
            )

            input_items.append({
                "type": "function_call_output",
                "call_id": tool_call.call_id,
                "output": tool_output
            })

    return "Maximum tool execution limit reached."