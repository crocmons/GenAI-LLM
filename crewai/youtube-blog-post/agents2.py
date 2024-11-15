from crewai import Agent
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_groq import ChatGroq
from tools import yt_tool
import os

from dotenv import load_dotenv
load_dotenv()

import os
os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")
os.environ["OPENAI_MODEL_NAME"]= os.getenv("OPENAI_MODEL_NAME")

# groq_api_key = os.getenv('GROQ_API_KEY')

# llm=ChatGroq(groq_api_key=groq_api_key,
#              model_name="llama3-8b-8192")


# llm = ChatGoogleGenerativeAI(
#     model="gemini-1.5-pro",
#     temperature=0.5,
#     verbose=True,
#     google_api_key= os.getenv("GOOGLE_API_KEY")
# )


## created a senior blog content researcher

blog_researcher = Agent(
    role = "Blog Researcher from Youtube Videos",
    goal = "get the relevant video content for the topic {topic} from Yt channel",
    verbose = True,
    memory = True,
    backstory = (
        "Expert in understanding videos in AI Data Science, Machine Learning and GEN AI and providing suggestions."
    ),
    tools=[yt_tool],
    allow_delegation = False

)

blog_writer = Agent(
    role="Blog Writer",
    goal = "Narrate compelling tech stories about the video {topic} from YT video",
    verbose=True,
    memory = True,
    backstory=(
        "With a flair for simplifying complex topics, you craft"
        "engaging narratives that captivate and educate, bringing new"
        "discoveries to light in an accessible manner."
    ),
    tools=[yt_tool],
    allow_delegation = False

)