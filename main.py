
import asyncio
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai.types import Content, Part
from my_agent.agent import root_agent


async def main():
    session_service = InMemorySessionService()
    
    runner = Runner(
        agent=root_agent,
        app_name="travel_assistant",
        session_service=session_service,
    )
    
    session = await session_service.create_session(
        app_name="travel_assistant",
        user_id="user_demo",
        session_id="session_001",
        state={
            "destination": "Paris",
            "travel_date": "15/07/2025",
            "budget_per_night": 100,
            "nights": 3,
            "interests": "musées, gastronomie, histoire",
        }
    )
    
    # Message de test
    user_message = Content(
        role="user",
        parts=[Part(text="Organise-moi un voyage à Paris du 15 au 18 juillet, budget ~500€, j'adore les musées et la gastronomie.")]
    )
    
    print("=" * 60)
    print("🌍 Assistant de Voyage ADK - Démonstration")
    print("=" * 60)
    
    # Exécution
    async for event in runner.run_async(
        user_id="user_demo",
        session_id="session_001",
        new_message=user_message,
    ):
        if event.is_final_response():
            print("\n📋 RÉPONSE FINALE :")
            print(event.content.parts[0].text)


if __name__ == "__main__":
    asyncio.run(main())