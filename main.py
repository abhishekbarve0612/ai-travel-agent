import asyncio

from dotenv import load_dotenv

from google.adk.apps.app import App

from agent import root_agent, attractions_agent

load_dotenv()

async def run_cli():
    pass

if __name__ == "__main__":
    asyncio.run(run_cli())