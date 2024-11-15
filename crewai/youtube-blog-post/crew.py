from crewai import Crew, Process
from agents2 import blog_researcher, blog_writer
from tasks2 import researcher_task, writer_task

crew = Crew(
    agents=[blog_researcher, blog_writer],
    tasks=[researcher_task, writer_task],
    process=Process.sequential,
    memory=True,
    cache=True,
    max_rpm=100,
    share_crew=True

)

result = crew.kickoff(inputs={"topic":'5 AI SaaS Ideas You Can Build in 2024'})
print(result)