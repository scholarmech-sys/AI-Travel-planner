
from crewai import Crew, Task, Process

from agents.weather_agent import create_weather_agent


def run_weather_crew(destination):

    # Create Weather Agent
    weather_agent = create_weather_agent()

    # Define Weather Research Task
    weather_task = Task(

        description=(
            "Research the current weather and three-day "
            "forecast for {destination}.\n\n"

            "Use your assigned weather tool to retrieve "
            "real weather information.\n\n"

            "Prepare a report covering:\n"

            "1. Current temperature.\n"
            "2. Weather conditions.\n"
            "3. Humidity and wind speed.\n"
            "4. Three-day weather forecast.\n"
            "5. Possible weather risks.\n"
            "6. Precautions for travelers.\n\n"

            "Clearly identify the forecast dates and "
            "destination's local timezone. Do not invent "
            "missing information."
        ),

        expected_output=(
            "A structured weather report containing "
            "current conditions, three-day forecast, "
            "weather risks and practical travel advice."
        ),

        agent=weather_agent
    )

    # Run the Crew sequentially
    travel_crew = Crew(

        agents=[weather_agent],

        tasks=[weather_task],

        process=Process.sequential,

        verbose=True
    )

    result = travel_crew.kickoff(
        inputs={"destination": destination}
    )

    return result.raw
