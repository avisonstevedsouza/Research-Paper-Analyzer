from crewai import Task
from agents import (
    paper_analyzer,
    summary_agent,
    citation_agent,
    insight_agent,
    review_agent
)

analysis_task = Task(
    description="""
Analyze the following research paper.

Research Paper:
{paper}

Extract:
- Title
- Authors
- Problem Statement
- Objective
- Methodology
- Dataset
- Experiments
- Results
""",
    expected_output="Structured research paper analysis.",
    agent=paper_analyzer
)

summary_task = Task(
    description="""
Using the previous analysis, write a professional executive summary.

The summary should contain:
- Purpose of the paper
- Methodology
- Major findings
- Conclusion

Length: 150-200 words.
""",
    expected_output="Executive summary.",
    agent=summary_agent,
    context=[analysis_task]
)

citation_task = Task(
    description="""
Extract every citation and reference mentioned in the research paper.

Return them as a clean numbered list.

If references are missing, mention that only in-text citations were found.
""",
    expected_output="List of references and citations.",
    agent=citation_agent,
    context=[analysis_task]
)

insights_task = Task(
    description="""
From the research paper analysis generate:

- Key Insights
- Practical Applications
- Limitations
- Future Scope

Use headings and bullet points.
""",
    expected_output="Insights and future work.",
    agent=insight_agent,
    context=[analysis_task]
)

review_task = Task(
    description="""
Review all previous outputs carefully.

Evaluate:

- Accuracy
- Completeness
- Missing Sections
- Strengths
- Weaknesses
- Suggestions
- Overall Score (1-10)

Rules:

- Do NOT invent references.
- Do NOT assume missing information.
- If information is unavailable in the paper, say "Not Available".
- Base every statement only on the uploaded research paper.
""",
    expected_output="Quality review.",
    agent=review_agent,
    context=[
        analysis_task,
        summary_task,
        citation_task,
        insights_task
    ]
)