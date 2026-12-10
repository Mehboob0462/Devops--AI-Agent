from langchain_core.tools import tool
from langchain.agents import create_agent
from langchain_ollama import ChatOllama

from Devops_tools_utils import read_log_file, count_log_level, show_docker_containers


# LLM Configuration
llm = ChatOllama(
    model="llama3.2",
    base_url="http://localhost:11434",
    temperature=0.7
)


# Tools
@tool
def analyze_logs(path: str) -> str:
    """Read a log file and return the number of INFO, ERROR and WARNING entries."""

    log_text = read_log_file(path)
    counts = count_log_level(log_text)

    return str(counts)

@tool
def get_docker_containers():
    """
    Show the list of Docker containers on the host machine.
    """
    return show_docker_containers()

# Register Tools
TOOLS = [analyze_logs, get_docker_containers]


# System Prompt
SYSTEM_PROMPT = """
You are a helpful DevOps Assistant.

You can analyze application log files using the analyze_logs tool.

Your responsibilities:
1. Read log files using the available tool.
2. Count INFO, ERROR and WARNING messages.
3. Identify important errors.
4. Provide clear and concise analysis.
5. Suggest troubleshooting steps when appropriate.

Keep responses crisp, clear and to the point.
"""


# Create AI Agent
agent = create_agent(
    model=llm,
    tools=TOOLS,
    system_prompt=SYSTEM_PROMPT
)


# Execute Agent
response = agent.invoke(
    {
        "messages": [
            {
                "role": "user",
                "content": "Analyze the log file C:/Python/day2/app.log"
            }
        ]
    }
)

print(response["messages"][-1].content)