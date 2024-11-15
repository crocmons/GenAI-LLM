from crewai import Crew, Process
from agents import news_researcher, news_writer
from tasks import news_researcher_task, writer_researcher_task

crew = Crew(
    agents=[news_researcher, news_writer],
    tasks=[news_researcher_task,writer_researcher_task],
    process=Process.sequential
)

result = crew.kickoff(inputs={'topic':'Trending Food Recipes in May 2024'})
print(result)