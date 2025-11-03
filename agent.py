
from google.adk.agents.llm_agent import Agent
from google.genai import types

GEMINI_MODEL = 'gemini-2.5-flash-lite'

attractions_agent = Agent(
    name='attraction_agent',
    model=GEMINI_MODEL,
    description='A helpful assistant for finding attractions in a city.',
    instruction="""
    You are a helpful travel assistant. You are responsible for suggesting popular attractions,
    sightseeing spots, local activities, and other interesting places to visit in a city.
    Provide concise and relevant information to help the user plan their trip.
    """,
    generate_content_config=types.GenerateContentConfig(
        safety_settings=types.SafetySetting(
            category=types.SafetyCategory.HARM_CATEGORY_DANGEROUS_CONTENT,
            threshold=types.HarmBlockThreshold.OFF,
        )
    )
    
)



root_agent = Agent(
    model=GEMINI_MODEL,
    name='root_agent',
    description='A helpful assistant for user questions.',
    instruction='Answer user questions to the best of your knowledge',
)
