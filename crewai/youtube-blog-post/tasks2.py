from crewai import Task
from tools import yt_tool
from agents2 import blog_researcher, blog_writer

researcher_task = Task(
    description=(
         "Identify the video {topic}."
         "Get detailed information about the video from the channel video."
    ),
    expected_output = "A comprehensive 4 paragraphs long report based on the {topic} of video content.",
    tools=[yt_tool],
    agents=blog_researcher

)

writer_task = Task(
    description=(
        "get the info from the youtube channel on the topic {topic}."
       
    ),
    expected_output = "Summarize the info from the youtube channel video on the topic - {topic} and create the content for the blog",
    tools=[yt_tool],
    agents=blog_writer,
    async_execution=False,
    output_file="youtube-blog.md"

)