import asyncio

from app.orchestrator import orchestrate


async def main():

    print("\n===== PRODUCTIVITY AI AGENT =====")

    while True:

        query = input("\nYou: ").strip()

        if query.lower() in ["exit", "quit","theek hai"]:
            print("Agent: Avjo tare!")
            break

        if not query:
            continue

        try:

            response = await orchestrate(query)

            print("\nAgent:", response)

        except Exception as error:

            print("\nError:", error)


if __name__ == "__main__":
    asyncio.run(main())