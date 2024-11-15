from crewai import Crew, Task, Agent
from crewai_tools import SerperDevTool
from langchain_groq import ChatGroq
from langchain_google_genai import ChatGoogleGenerativeAI
import os
from dotenv import load_dotenv
load_dotenv()

# API Keys for different LLMs and tools
groq_key = os.getenv("GROQ_API_KEY")
gemini_key = os.getenv("GOOGLE_API_KEY")
serper_key = os.getenv("SERPER_API_KEY")

# Load Groq and Google LLMs
groq_llm = ChatGroq(
    api_key=groq_key,
    model="llama-3.2-90b-text-preview",
    temperature=0,
    max_retries=2
)

gemini_llm = ChatGoogleGenerativeAI(
    google_api_key=gemini_key,
    model="gemini-1.5-pro-002",
    temperature=0,
    timeout=None,
    max_retries=2
)

# Tool for searching the web for keynote events and research
search = SerperDevTool()

# Create the Researcher agent focused on finding keynote opportunities
researcher_agent = Agent(
    llm=groq_llm,
    function_calling_llm=gemini_llm,
    role="Keynote Marketplace Researcher",
    goal="Find top keynote speaking opportunities in emerging technology fields like AI, Data Science, and Innovation.",
    backstory="You are an experienced marketplace researcher focused on identifying the best keynote speaking opportunities in technology events.",
    allow_delegation=False,
    tools=[search],
    verbose=1
)

# Create the Writer agent for drafting keynote speeches
writer_agent = Agent(
    llm=groq_llm,
    role="Keynote Speech Writer",
    goal="Write engaging keynote speeches based on researched opportunities.",
    backstory="You are a skilled speechwriter, specializing in drafting keynote speeches on technology and innovation topics.",
    allow_delegation=False,
    verbose=1
)

# Create the HR agent to focus on keynote event staffing and engagement strategies
hr_agent = Agent(
    llm=groq_llm,
    role="HR Marketplace Strategist",
    goal="Develop HR strategies for engaging speakers and optimizing keynote events.",
    backstory="You are a seasoned HR strategist focusing on enhancing speaker engagement and improving marketplace dynamics.",
    allow_delegation=False,
    verbose=1
)

# Task 1: Research keynote speaking opportunities
task1 = Task(
    description="Search the internet and find 5 prominent keynote speaking opportunities in fields like AI, Data Science, or Innovation.",
    expected_output="A detailed bullet point summary on each of the keynote opportunities. Each bullet point should cover the event, location, date, and why it's a promising opportunity.",
    output_file="task1output.txt",
    agent=researcher_agent
)

# Task 2: Write a keynote speech
task2 = Task(
    description="Write an engaging keynote speech for one of the identified events.",
    expected_output="A detailed keynote speech with an introduction, main body, and conclusion, focusing on emerging technology trends and their business impact.",
    output_file="task2output.txt",
    agent=writer_agent
)

# Task 3: Develop HR strategies for engaging speakers
task3 = Task(
    description="Create HR engagement strategies to attract and retain keynote speakers for upcoming events.",
    expected_output="A comprehensive strategy document outlining approaches for speaker engagement, retention, and feedback mechanisms.",
    output_file="task3output.txt",
    agent=hr_agent
)

# Crew setup: Assign the tasks to the agents
crew = Crew(
    agents=[researcher_agent, writer_agent, hr_agent],
    tasks=[task1, task2, task3],
    verbose=1
)

# Kick off the task execution
print(crew.kickoff())
