from agent import EmailPersonalizeAgents
from task import PersonalizeEmailTask
import csv
import os
import time
from crewai import Crew
from langchain_groq import ChatGroq
from dotenv import load_dotenv
load_dotenv()


email_template = """
Hey [Name]!

Just a quick reminder that we have a Skool community where you can 
join us for weekly coaching calls every Tuesday at 6 PM Eastern time.
The community is completely free and we're about to hit the 500
user milestone. We'd love to have you join us!

If you have any questions or need help with your projects, 
this is a great place to connect with others and get support. 

If you're enjoying the AI-related content, make sure to check out 
some of the other videos on my channel. Don't forget to hit that 
like and subscribe button to stay updated with the latest content. 
Looking forward to seeing you in the community!

Best regards,
Ilma Salsabil
"""

agents = EmailPersonalizeAgents()

email_personalizer = agents.personalized_email_agent()
ghostwritter = agents.ghostwriter_agent()

tasks = PersonalizeEmailTask()

personalize_email_tasks = []
ghostwrite_email_tasks = []


csv_file_path = 'data/clients_small.csv'

with open(csv_file_path, mode="r", newline='') as file:
    reader = csv.DictReader(file)
    for row in reader:
        recipient = {
            'first_name':row['first_name'],
            'last_name':row['last_name'],
            'email':row['email'],
            'bio':row['bio'],
            'last_conversation':row['last_conversation']
        }

        personalize_email_task = tasks.personalize_email(
            agent=email_personalizer,
            recipient=recipient,
            email_template=email_template
        )

        ghostwrite_email_task = tasks.ghostwrite_email(
            agent=ghostwritter,
            draft_email=personalize_email_task,
            recipient=recipient,
        
        )

        personalize_email_tasks.append(personalize_email_task)
        ghostwrite_email_tasks.append(ghostwrite_email_task)

crew = Crew(
    agents=[
        email_personalizer,
        ghostwritter
    ],
    tasks = [
        *personalize_email_tasks,
        *ghostwrite_email_tasks
    ],
    max_rpm=29
)        

start_time = time.process_time()

results = crew.kickoff()

# print(results)

end_time = time.process_time()

elapsed_time = end_time - start_time

print(f"Crew kickoff took {elapsed_time}seconds.")
print("Crew Usage", crew.usage_metrics)