import os                  # Environment variables and file paths
import certifi             # SSL certificates
import requests            # Making HTTP requests
from dotenv import load_dotenv  # Loading API keys from .env

from langchain_groq import ChatGroq
# Connects LangChain with Groq LLMs

from langchain_community.tools.tavily_search import TavilySearchResults
# Provides web search functionality through Tavily

from langchain import hub
# Fetches prompts from LangChain Hub

from langchain.tools import tool
# Converts Python functions into LangChain tools

from langchain.agents import create_react_agent,AgentExecutor


os.environ["SSL_CERT_FILE"] = certifi.where()
load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
TAVILY_API_KEY=os.getenv("TAVILY_API_KEY")

WEATHERSTACK_API_KEY = os.getenv("WEATHERSTACK_API_KEY")
search_tool = TavilySearchResults(max_results=2)
@tool
def get_weather_data(city: str) -> str:
    """
    Fetch current weather information for a city.
    """

    url = (
        f"https://api.weatherstack.com/current?"
        f"access_key={WEATHERSTACK_API_KEY}&query={city}"
    )

    response = requests.get(url)

    data = response.json()

    if "current" not in data:
        return f"Could not fetch weather data for {city}"

    return (
        f"City: {city}\n"
        f"Temperature: {data['current']['temperature']}°C\n"
        f"Weather: {data['current']['weather_descriptions'][0]}\n"
        f"Humidity: {data['current']['humidity']}%"
    )
result = search_tool.invoke("What is the captial of France?")
result
llm = ChatGroq(
    model="qwen/qwen3.8-27b",
    temperature=0
)
response = llm.invoke("which year we are in curently")

print(response.content)
prompt = hub.pull("hwchase17/react")
tools =  [search_tool,get_weather_data]
#The purpose of this prompt is to teach your LLM how to behave like an agent and how to use the tools available to it.
prompt 

#Create Agent
agent = create_react_agent(
    llm = llm,
    tools = tools,
    prompt = prompt
)
agent_executer = AgentExecutor(
  agent=agent,
  tools=tools,
  verbose=True
 )
# run the agent executer

response = agent_executer.invoke({
    "input":(
        "Tell me the weather of Jaipur"
    )
})
print(response["output"])
 

