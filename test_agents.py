from agents import paper_analyzer

response = paper_analyzer.llm.call(
    "What is Artificial Intelligence? Answer in two sentences."
)

print(response)