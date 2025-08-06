from google.adk.agents import LlmAgent
from app import config, tools

# --- AGENT --- #
calcul_agent = LlmAgent(
    model = "gemini-2.5-flash",
    name = config.NAME,
    description = config.DESCRIPTION,
    instruction = config.INSTRUCTION,
    output_key = config.OUTPUT_KEY,
    tools = [
        tools.compute_operation_opstr,
    ],
)

root_agent = calcul_agent