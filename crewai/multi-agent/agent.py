from crewai import Crew, Task, Agent
from crewai_tools import SerperDevTool
from langchain_groq import ChatGroq
from langchain_google_genai import ChatGoogleGenerativeAI
# from langchain_anthropic import ChatAnthropic
import os
from dotenv import load_dotenv
load_dotenv()

# claude_key = os.getenv("ANTHROPIC_API_KEY")
groq_key = os.getenv("GROQ_API_KEY")
gemini_key = os.getenv("GOOGLE_API_KEY")
serper_key = os.getenv("SERPER_API_KEY")

groq_llm = ChatGroq(
    api_key=groq_key,
    model="llama-3.2-90b-text-preview",
    temperature=0,
    max_tokens=1024,
    max_retries=2
)

# claude_llm = ChatAnthropic(
#     model_name="claude-3-5-sonnet-20240620",
#     temperature=0,
#     max_tokens_to_sample=1024,
#     timeout=None,
#     max_retries=2,
#     api_key=claude_key
# )

gemini_llm = ChatGoogleGenerativeAI(
    google_api_key=gemini_key,
    model="gemini-1.5-pro-002",
    temperature=0,
    timeout=None,
    max_retries=2
)

# tools
search = SerperDevTool()

# create an agent
researcher_agent = Agent(
    llm = groq_llm,
    function_calling_llm = gemini_llm,
    role = "Senior AI Researcher",
    goal = "Find promising research in the field of quantum computing.",
    backstory="You are a veteran quantum computing researcher with a background in modern physics.",
    allow_delegation = False,
    tools = [search],
    verbose = 1
)

writer_agent = Agent(
    llm = groq_llm,
    role = "Senior Speech Writer",
    goal="Write engaging and witty keynote speeches from provided research.",
    backstory = "You are a veteran quantum computing writer with a background in modern physics.",
    allow_delegation = False,
    verbose = 1
)


task1 = Task(
    description="Search the internet and find 5 examples of promising AI research.",
    expected_output="A detailed bullet point summary on each of the topics. Each bullet point should cover the topic, background and why the innovation is useful.",
    output_file="task1output.txt",
    agent = researcher_agent
)


task2 = Task(
    description="Write an engaging keynote speech on quantum computing.",
    expected_output="A detailed keynote speech with an intro, body and conclusion.",
    output_file="task2output.txt",
    agent = writer_agent
)

crew = Crew(
    agents=[researcher_agent,writer_agent],
    tasks=[task1, task2],
    verbose=1
)

print(crew.kickoff())