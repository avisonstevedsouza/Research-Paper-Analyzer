from crewai import Crew, Process

from agents import (
    paper_analyzer,
    summary_agent,
    citation_agent,
    insight_agent,
    review_agent
)

from tasks import (
    analysis_task,
    summary_task,
    citation_task,
    insights_task,
    review_task
)


def get_research_crew():

    crew = Crew(
        agents=[
            paper_analyzer,
            summary_agent,
            citation_agent,
            insight_agent,
            review_agent
        ],
        tasks=[
            analysis_task,
            summary_task,
            citation_task,
            insights_task,
            review_task
        ],
        process=Process.sequential,
        verbose=True
    )

    return crew