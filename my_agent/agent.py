from google.adk.agents import LlmAgent, SequentialAgent, ParallelAgent
from google.adk.models.lite_llm import LiteLlm
from .tools.travel_tools import (
    search_flights,
    search_hotels,
    get_activities,
    calculate_budget,
)
import os

MODEL = LiteLlm(model=os.getenv("ADK_MODEL_NAME", "ollama/gemma2:2b"))

# ─────────────────────────────────────────────
# CONTRAINTE 6 : CALLBACKS
# ─────────────────────────────────────────────

def log_before_agent(callback_context):
    """Callback before_agent : log le début d'exécution."""
    print(f"\n[LOG] ▶ Agent '{callback_context.agent_name}' démarre...")
    return None

def log_after_agent(callback_context):
    """Callback after_agent : log la fin d'exécution."""
    print(f"[LOG] ✓ Agent '{callback_context.agent_name}' terminé.\n")
    return None

# ─────────────────────────────────────────────
# CONTRAINTE 1 + 2 : AGENTS LLM + TOOLS
# ─────────────────────────────────────────────

flight_agent = LlmAgent(
    name="flight_agent",
    model=MODEL,
    description="Spécialiste vols.",
    instruction="""Tu es un expert en vols aériens.
Utilise search_flights pour trouver des vols vers la destination demandée.
Présente les 3 options avec prix et durée.""",
    tools=[search_flights],
    output_key="flight_results",
    before_agent_callback=log_before_agent,
    after_agent_callback=log_after_agent,
)

hotel_agent = LlmAgent(
    name="hotel_agent",
    model=MODEL,
    description="Spécialiste hôtels.",
    instruction="""Tu es un expert en hébergement.
Utilise search_hotels pour trouver des hôtels selon la demande.
Recommande le meilleur rapport qualité-prix.""",
    tools=[search_hotels],
    output_key="hotel_results",
    before_agent_callback=log_before_agent,
    after_agent_callback=log_after_agent,
)

activity_agent = LlmAgent(
    name="activity_agent",
    model=MODEL,
    description="Spécialiste activités touristiques.",
    instruction="""Tu es un guide touristique expert.
Utilise get_activities pour proposer des activités variées selon la demande.""",
    tools=[get_activities],
    output_key="activity_results",
    before_agent_callback=log_before_agent,
    after_agent_callback=log_after_agent,
)

budget_agent = LlmAgent(
    name="budget_agent",
    model=MODEL,
    description="Analyste budget voyage.",
    instruction="""Tu es un analyste budget.
Les recherches précédentes ont donné :
- Vols : {flight_results}
- Hôtels : {hotel_results}  
- Activités : {activity_results}

Utilise calculate_budget pour estimer le coût total.
Présente un résumé clair avec le total et des conseils.""",
    tools=[calculate_budget],
    output_key="budget_summary",
    before_agent_callback=log_before_agent,
    after_agent_callback=log_after_agent,
)

# ─────────────────────────────────────────────
# CONTRAINTE 3 : WORKFLOW AGENTS
# ─────────────────────────────────────────────

research_parallel = SequentialAgent(
    name="research_parallel",
    description="Recherche vols, hôtels et activités.",
    sub_agents=[flight_agent, hotel_agent, activity_agent],
)

travel_pipeline = SequentialAgent(
    name="travel_pipeline",
    description="Pipeline complet : recherche → budget.",
    sub_agents=[research_parallel, budget_agent],
)

# ─────────────────────────────────────────────
# CONTRAINTE 5 : transfer_to_agent + AgentTool
# ─────────────────────────────────────────────

# AgentTool : on crée des agents standalone pour invocation comme outil
from google.adk.tools.agent_tool import AgentTool

flight_tool_agent = LlmAgent(
    name="flight_tool_agent",
    model=MODEL,
    description="Recherche de vols invocable comme outil.",
    instruction="Utilise search_flights pour trouver des vols selon la demande.",
    tools=[search_flights],
)

flight_as_tool = AgentTool(agent=flight_tool_agent)  # ✅ AgentTool

# Agent direct pour transfer_to_agent
hotel_agent_direct = LlmAgent(
    name="hotel_agent_direct",
    model=MODEL,
    description="Spécialiste hôtels pour délégation directe.",
    instruction="Utilise search_hotels pour trouver des hôtels selon la demande.",
    tools=[search_hotels],
)

# ─────────────────────────────────────────────
# ROOT AGENT
# ─────────────────────────────────────────────

root_agent = LlmAgent(
    name="travel_assistant",
    model=MODEL,
    description="Assistant de voyage qui orchestre la planification complète.",
    instruction="""Tu es un assistant de voyage professionnel et sympathique.

Pour une demande de voyage complète :
- Délègue à travel_pipeline via transfer_to_agent
- Présente ensuite un résumé lisible en français

Pour une recherche de vols uniquement :
- Utilise l'outil flight_as_tool

Pour une recherche d'hôtels uniquement :
- Délègue à hotel_agent_direct via transfer_to_agent

Sois toujours enthousiaste et propose des conseils pratiques !""",
    tools=[flight_as_tool],                              # ✅ AgentTool
    sub_agents=[travel_pipeline, hotel_agent_direct],    # ✅ transfer_to_agent
    before_agent_callback=log_before_agent,
)