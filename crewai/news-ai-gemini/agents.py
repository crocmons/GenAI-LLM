from crewai import Agent
from langchain_google_genai import ChatGoogleGenerativeAI
from tools import tool
import os
from langchain_groq import ChatGroq
from dotenv import load_dotenv
load_dotenv()

groq_api_key = os.getenv('GROQ_API_KEY')

llm=ChatGroq(groq_api_key=groq_api_key,
             model_name="llama3-8b-8192")


#call gemini
# llm = ChatGoogleGenerativeAI(
#     model="gemini-1.5-flash",
#     verbose=True,
#     temperature=0.5,
#     google_api_key=os.getenv("GOOGLE_API_KEY")
# )

# senior reasearcher agent with memory and verbose mode

news_researcher = Agent(
    role="Senior Researcher",
    goal = "Uncover ground breaking technologies in {topic}",
    verbose=True,
    memory = True,
    backstory = (
        "Driven by curiosity, you're at the forefront of innovation, eager to explore and share knowledge that could change the world."
    ),
    tools=[tool],
    llm = llm,
    allow_delegation=True

)

## creating writer agent with custom tools responsible in writing news blog

news_writer = Agent(
    role="Writer Researcher",
    goal = "Narrate compelling tech stories about {topic}",
    verbose=True,
    memory = True,
    backstory = (
        "With a flair for simplifying complex topics, you craft engaging naratives that captative and educate, bringing new discoveries to light in an accessible manner."
    ),
    tools=[tool],
    llm = llm,
    allow_delegation=False

)

