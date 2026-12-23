
import streamlit as st

from crew.travel_crew import run_weather_crew


# Page configuration
st.set_page_config(
    page_title="AI Travel Planner",
    page_icon="🌍",
    layout="wide"
)


# Application heading
st.title("🌍 AI Multi-Agent Travel Planner")

st.write(
    "Your intelligent international travel assistant. "
    "Explore destinations with specialized AI agents."
)

st.divider()


# Destination input
st.subheader("Where would you like to travel?")

with st.form("travel_form"):

    country = st.text_input(
        "Enter destination country or city",
        placeholder="Example: Japan, Tokyo, France..."
    )

    submitted = st.form_submit_button(
        "Explore Destination",
        type="primary"
    )


# Execute Weather Agent
if submitted:

    if not country.strip():

        st.warning("Please enter a destination.")

    else:

        st.subheader(f"Travel destination: {country}")

        with st.spinner(
            "Our AI Weather Specialist is researching..."
        ):

            try:

                result = run_weather_crew(country)

                st.success("Weather research completed!")

                st.markdown("### 🌦️ Weather Report")

                st.markdown(result)

            except Exception as e:

                st.error(
                    f"Something went wrong: {str(e)}"
                )

                st.info(
                    "Please check your Groq API key, "
                    "dependencies and Streamlit logs."
                )


st.divider()

st.caption(
    "Powered by CrewAI | Groq | Open-Meteo | Streamlit"
)
