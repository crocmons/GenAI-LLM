import os
from typing import List
from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder, HumanMessagePromptTemplate, SystemMessagePromptTemplate
from langchain.agents import create_structured_chat_agent
from langchain.tools.render import format_tool_to_openai_function
from langchain_groq.chat_models import ChatGroq
from langchain_community.utilities.polygon import PolygonAPIWrapper
from langchain_community.tools import PolygonLastQuote, PolygonTickerNews, PolygonFinancials, PolygonAggregates
from dotenv import load_dotenv
from langchain_core.runnables import RunnablePassthrough
from langchain_core.agents import AgentFinish
from langgraph.graph import END, Graph

load_dotenv()

# Define the system message
system_message = SystemMessagePromptTemplate.from_template(
    "You are an AI assistant designed to help with financial analysis using Polygon.io data. "
    "You have access to the following tools:\n\n{tools}\n\n"
    "Use these tools to answer the user's questions."
)

# Define the human message
human_message = HumanMessagePromptTemplate.from_template("{input}")

# Create the chat prompt template
prompt = ChatPromptTemplate.from_messages([
    system_message,
    human_message,
    MessagesPlaceholder(variable_name="agent_scratchpad"),
])

groq_api_key = os.getenv("GROQ_API_KEY")

llm = ChatGroq(
    model="llama-3.2-90b-text-preview",
    api_key=groq_api_key,
    temperature=0,
)

polygon = PolygonAPIWrapper(
    polygon_api_key=os.getenv("POLYGON_API_KEY")
)

tools = [
    PolygonLastQuote(api_wrapper=polygon),
    PolygonTickerNews(api_wrapper=polygon),
    PolygonFinancials(api_wrapper=polygon),
    PolygonAggregates(api_wrapper=polygon),
]

# Define the tools_renderer function
def tools_renderer(tools):
    return "\n\n".join([format_tool_to_openai_function(tool) for tool in tools])

agent_runnable = create_structured_chat_agent(
    llm=llm,
    tools=tools,
    prompt=prompt,
    tools_renderer=tools_renderer
)

agent = RunnablePassthrough.assign(
    agent_outcome = agent_runnable
)

def execute_tools(data):
    agent_action = data.pop('agent_outcome')
    tool_to_use = {t.name: t for t in tools}[agent_action.tool]
    observation = tool_to_use.invoke(agent_action.tool_input)
    data['intermediate_steps'].append((agent_action, observation))
    return data

def should_continue(data):
    if isinstance(data["agent_outcome"], AgentFinish):
        return "exit"
    else:
        return "continue"

workflow = Graph()

workflow.add_node("agent", agent)
workflow.add_node("tools", execute_tools)
workflow.set_entry_point("agent")
workflow.add_conditional_edges(
    "agent",
    should_continue,
    {
        "continue": "tools",
        "exit": END
    }
)

workflow.add_edge('tools', 'agent')
chain = workflow.compile()

try:
    result = chain.invoke({
        "input": "What has been ANBB's daily closing price between March 7, 2024 and March 14, 2024?",
        "intermediate_steps": []
    })
    print("Raw result:", result)
    
    if isinstance(result['agent_outcome'], AgentFinish):
        output = result['agent_outcome'].return_values.get("output", "No output found")
        print("Processed output:", output)
    else:
        print("Agent did not finish. Last action:", result['agent_outcome'])
except Exception as e:
    print(f"An error occurred: {e}")