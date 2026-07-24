from crewai import Agent, LLM

# Local Ollama LLM
llm = LLM(
    model="ollama/llama3.2",
    base_url="http://localhost:11434"
)

boss_agent = Agent(
    role="Boss Agent",
    goal="Coordinate the entire research paper analysis workflow.",
    backstory="You delegate tasks to specialized agents and combine their outputs into a final research brief.",
    llm=llm,
    verbose=True
)

paper_analyzer = Agent(
    role="Paper Analyzer",
    goal="Extract methodology, problem statement, experiments, and findings.",
    backstory="You are an expert academic researcher who carefully analyzes research papers.",
    llm=llm,
    verbose=True
)

summary_agent = Agent(
    role="Summary Generator",
    goal="Generate a 150-200 word executive summary.",
    backstory="You write concise summaries for researchers and professionals.",
    llm=llm,
    verbose=True
)

citation_agent = Agent(
    role="Citation Extractor",
    goal="Extract all references and citations from the paper.",
    backstory="You specialize in identifying references and related work.",
    llm=llm,
    verbose=True
)

insight_agent = Agent(
    role="Key Insights Agent",
    goal="Generate practical takeaways, limitations and future work.",
    backstory="You identify the most valuable insights from research papers.",
    llm=llm,
    verbose=True
)

review_agent = Agent(
    role="Review Agent",
    goal="Review outputs for quality, accuracy and completeness.",
    backstory="You are a strict reviewer who scores responses from 1-10 and suggests improvements.",
    llm=llm,
    verbose=True
)