
import os
import requests
import certifi
import streamlit as st

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_community.tools.tavily_search import TavilySearchResults
from langchain import hub
from langchain.tools import tool
from langchain.agents import create_react_agent, AgentExecutor


# ---------------------------------
# 1. Streamlit Configuration
# ---------------------------------

st.set_page_config(
    page_title="AURA | AI Assistant",
    page_icon="✨",
    layout="wide"
)


# ---------------------------------
# 2. Environment Setup
# ---------------------------------

os.environ["SSL_CERT_FILE"] = certifi.where()
load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")
WEATHERSTACK_API_KEY = os.getenv("WEATHERSTACK_API_KEY")


# ---------------------------------
# 3. Weather Tool
# ---------------------------------

@tool
def get_weather_data(city: str) -> str:
    """Fetch current weather information for a city."""

    if not WEATHERSTACK_API_KEY:
        return "WeatherStack API key is missing."

    try:
        response = requests.get(
            "https://api.weatherstack.com/current",
            params={
                "access_key": WEATHERSTACK_API_KEY,
                "query": city
            },
            timeout=10
        )

        response.raise_for_status()
        data = response.json()

        if "current" not in data:
            return f"Could not fetch weather data for {city}"

        current = data["current"]

        return (
            f"City: {city}\n"
            f"Temperature: {current['temperature']}°C\n"
            f"Weather: {current['weather_descriptions'][0]}\n"
            f"Humidity: {current['humidity']}%"
        )

    except requests.RequestException as e:
        return f"Weather request failed: {e}"


# ---------------------------------
# 4. Create Agent
# ---------------------------------

@st.cache_resource
def create_agent():

    if not GROQ_API_KEY:
        raise ValueError("GROQ_API_KEY missing in .env")

    if not TAVILY_API_KEY:
        raise ValueError("TAVILY_API_KEY missing in .env")

    llm = ChatGroq(
        model="qwen/qwen3.8-27b",
        temperature=0,
        max_tokens=500
    )

    search_tool = TavilySearchResults(max_results=2)

    tools = [search_tool, get_weather_data]

    prompt = hub.pull("hwchase17/react")

    agent = create_react_agent(
        llm=llm,
        tools=tools,
        prompt=prompt
    )

    agent_executor = AgentExecutor(
        agent=agent,
        tools=tools,
        verbose=False,
        handle_parsing_errors=True,
        max_iterations=5
    )

    return agent_executor


# ---------------------------------
# 5. Initialize Agent
# ---------------------------------

try:
    agent_executor = create_agent()

except Exception as e:
    st.error(f"Agent initialization failed: {e}")
    st.stop()


# ---------------------------------
# 6. AURA UI Styling
# ---------------------------------

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: linear-gradient(135deg, #0b1020, #111827, #15112b);
    color: #f8fafc;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    max-width: 1050px;
    padding-top: 2rem;
}

section[data-testid="stSidebar"] {
    background: #0b1020;
    border-right: 1px solid #252b42;
}

.brand {
    font-size: 30px;
    font-weight: 800;
    letter-spacing: 3px;
    background: linear-gradient(90deg, #a78bfa, #38bdf8);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.brand-sub {
    color: #8993aa;
    font-size: 12px;
    letter-spacing: 2px;
}

.welcome {
    text-align: center;
    padding: 55px 20px 30px;
}

.welcome h1 {
    font-size: 42px;
    font-weight: 800;
    color: white;
}

.welcome p {
    color: #a1a9bd;
    font-size: 16px;
}

.gradient-text {
    background: linear-gradient(90deg, #a78bfa, #38bdf8);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

div[data-testid="stChatMessage"] {
    background: rgba(255,255,255,0.035);
    border: 1px solid #303750;
    border-radius: 16px;
    padding: 15px;
    margin-bottom: 12px;
}

div[data-testid="stChatInput"] {
    border: 1px solid #454568;
    border-radius: 16px;
}

.stButton > button {
    border-radius: 12px;
    border: 1px solid #454568;
    background: #191d34;
    color: white;
}

.stButton > button:hover {
    border-color: #a78bfa;
    color: #c4b5fd;
}

</style>
""", unsafe_allow_html=True)


# ---------------------------------
# 7. Sidebar
# ---------------------------------

with st.sidebar:

    st.markdown(
        '<div class="brand">✦ AURA</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="brand-sub">YOUR INTELLIGENT COMPANION</div>',
        unsafe_allow_html=True
    )

    st.divider()

    st.markdown("### ⚡ Capabilities")

    st.markdown("""
    🔎 **Web Intelligence**

    Search the internet for information.

    🌤️ **Live Weather**

    Get current weather conditions.

    🧠 **AI Conversations**

    Explore ideas and ask questions.
    """)

    st.divider()

    if st.button("🗑️ Clear conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.caption("Powered by Groq · LangChain · Tavily")


# ---------------------------------
# 8. Chat History
# ---------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []


# ---------------------------------
# 9. Welcome Screen
# ---------------------------------

if not st.session_state.messages:

    st.markdown("""
    <div class="welcome">
        <div style="font-size:48px;">✦</div>
        <h1>Hey Shreyansh 👋</h1>
        <h2 class="gradient-text">I'm AURA.</h2>
        <p>
            Your personal AI companion for knowledge,
            real-time information and exploration.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### ✨ What would you like to explore?")

    col1, col2, col3 = st.columns(3)

    with col1:
        with st.container(border=True):
            st.markdown("### 🌤️ Weather")
            st.caption("Check weather in any city.")

    with col2:
        with st.container(border=True):
            st.markdown("### 🔎 Research")
            st.caption("Discover the latest information.")

    with col3:
        with st.container(border=True):
            st.markdown("### 🧠 Explore")
            st.caption("Ask anything and learn.")


# ---------------------------------
# 10. Display Chat History
# ---------------------------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# ---------------------------------
# 11. Chat Input
# ---------------------------------

user_input = st.chat_input("Message AURA...")

if user_input:

    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):

        with st.spinner("AURA is thinking... ✨"):

            try:
                response = agent_executor.invoke({
                    "input": user_input
                })

                answer = response["output"]

                st.markdown(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as e:

                error_message = f"Something went wrong: {e}"

                st.error(error_message)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": error_message
                })
