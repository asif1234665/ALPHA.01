from crewai import Agent, Task, Crew
from langchain_openai import ChatOpenAI

class AlphaAgents:
    def __init__(self, api_key):
        self.llm = ChatOpenAI(model="gpt-4o", openai_api_key=api_key)

    def recruiter_agent(self):
        return Agent(
            role='Senior Technical Recruiter',
            goal='Evaluate if a job is legitimate and matches the user profile.',
            backstory='Expert in identifying high-quality job opportunities and spotting scams.',
            llm=self.llm,
            verbose=True
        )

    def resume_agent(self):
        return Agent(
            role='Resume Optimization AI',
            goal='Tailor resumes to bypass ATS filters and match job keywords.',
            backstory='A specialized AI trained on 1 million successful job applications.',
            llm=self.llm,
            verbose=True
        )

def run_alpha_workflow(api_key, job_desc, user_profile):
    agents = AlphaAgents(api_key)
    
    task1 = Task(
        description=f"Analyze this job for legitimacy and fit: {job_desc}. Profile: {user_profile}",
        agent=agents.recruiter_agent(),
        expected_output="A score from 1-10 on match quality and a legitimacy check."
    )
    
    crew = Crew(agents=[agents.recruiter_agent()], tasks=[task1])
    return crew.kickoff()