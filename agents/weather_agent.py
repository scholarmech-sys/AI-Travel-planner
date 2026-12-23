
from crewai import Agent

from config.llm_config import get_groq_llm
from tools.weather_tools import get_weather


def create_weather_agent():

    llm = get_groq_llm()

    weather_agent = Agent(

        role="International Weather Specialist",

        goal=(
            "Analyze the current weather and forecast "
            "of the travel destination. Explain weather "
            "conditions and provide practical precautions "
            "for international travelers."
        ),

        backstory=(
            "You are an experienced international weather "
            "research specialist. You analyze real weather "
            "data and explain its impact on travelers. "
            "You never invent weather readings or forecasts."
        ),

        llm=llm,

        tools=[get_weather],

        verbose=True,

        max_iter=4,

        allow_delegation=False
    )

    return weather_agent
