# ✦ AURA — Adaptive Utility & Research Assistant

**An AI-powered assistant that thinks, searches, and fetches real-time information using an intelligent ReAct agent.**

AURA is built using Python, LangChain, Groq, and Streamlit. It combines conversational AI with external tools to answer questions, search the web, and retrieve live weather information.

🌐 **Live Demo:** [AURA — Try it here](https://genai-agent-hmc6.onrender.com)

---

## ✨ Features

- 💬 **AI Chat:** Ask questions, explore ideas, and get intelligent responses.
- 🔎 **Web Search:** Retrieve up-to-date information using Tavily Search.
- 🌤️ **Live Weather:** Get current weather conditions for any city using WeatherStack.
- 🧠 **Intelligent Tool Selection:** ReAct agent decides when and which tool to use.
- 🔄 **Reasoning & Acting:** Iteratively processes tool results before generating the final response.
- ☁️ **Cloud Deployment:** Hosted on Render for online access.

## ⚙️ How It Works — Complete Workflow

AURA follows the **ReAct (Reasoning + Acting)** architecture, allowing the LLM to decide whether a question requires an external tool or can be answered directly.

```mermaid
flowchart TD
    A([User enters a query]) --> B[Streamlit Chat Interface]
    B --> C[LangChain ReAct Agent]
    C --> D[Groq LLM]

    D --> E{Is a tool required?}

    E -->|No| F[Generate Final Response]

    E -->|Web Search| G[Tavily Search API]
    E -->|Weather| H[WeatherStack API]

    G --> I[Tool Observation]
    H --> I

    I --> J[Return Observation to Agent]
    J --> C

    F --> K[Display Response in Streamlit]
    K --> L([User receives answer])
```

### Workflow Explained

1. **User Input:** User submits a question through the Streamlit chat interface.
2. **Agent Processing:** The LangChain ReAct agent receives the query.
3. **LLM Reasoning:** Groq-powered LLM analyzes the query and determines whether an external tool is required.
4. **Tool Selection:**
   - Tavily Search for current or up-to-date information.
   - WeatherStack for live weather conditions.
   - No tool when the question can be answered directly.
5. **Tool Execution:** The selected tool executes its API request and returns the observation.
6. **Iterative Reasoning:** The agent uses the observation to continue its reasoning and decide whether another action is needed.
7. **Final Response:** The LLM generates the final answer, which is displayed in the Streamlit interface.

## 🧰 Tech Stack

| Layer                | Technology    |
| -------------------- | ------------- |
| Programming Language | Python        |
| Frontend             | Streamlit     |
| Agent Framework      | LangChain     |
| Agent Architecture   | ReAct         |
| LLM                  | Groq          |
| Web Search           | Tavily        |
| Weather API          | WeatherStack  |
| Configuration        | Python Dotenv |
| Deployment           | Render        |

## 🚀 Run Locally

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd <YOUR_PROJECT_FOLDER>
```

### 2. Install dependencies

```bash
pip install streamlit langchain langchain-community langchain-groq langchainhub python-dotenv requests certifi tavily-python
```

### 3. Configure environment variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
WEATHERSTACK_API_KEY=your_weatherstack_api_key
```

### 4. Start the application

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal to start using AURA.

## ☁️ Deployment — Render

AURA is deployed on **Render**, making it accessible online without requiring local setup.

**Live Application:** [https://genai-agent-hmc6.onrender.com](https://genai-agent-hmc6.onrender.com)

Deployment configuration:

- **Platform:** Render
- **Framework:** Streamlit
- **Start Command:**

```bash
streamlit run app.py --server.port $PORT --server.address 0.0.0.0
```

- **Environment Variables:** Configure `GROQ_API_KEY`, `TAVILY_API_KEY`, and `WEATHERSTACK_API_KEY` in the Render dashboard.

