from langchain_ollama import ChatOllama
from langchain_core.tools import tool
from langchain.agents import create_tool_calling_agent
from langchain.agents import AgentExecutor
from langchain_core.prompts import ChatPromptTemplate

# 1. Initialize Qwen 2.5
llm = ChatOllama(model="qwen2.5", temperature=0)

# 2. Define a tool
@tool
def get_system_status():
    """Returns the current status of the server."""
    return "All systems are operational."

tools = [get_system_status]

# 3. Create the prompt
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a Senior Agentic AI. Use tools when needed."),
    ("human", "{input}"),
    ("placeholder", "{agent_scratchpad}"),
])

# 4. Assemble the Agent
agent = create_tool_calling_agent(llm, tools, prompt)
agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)

# 5. Run it!
if __name__ == "__main__":
    query = "Hey, check the server status for me."
    agent_executor.invoke({"input": query})