from pdf_reader import extract_text_from_pdf
from crew import get_research_crew
from output_manager import save_all_outputs

PDF_PATH = "papers/sample.pdf"

print("=" * 60)
print("AI Research Paper Analyzer")
print("=" * 60)

# Read PDF
paper = extract_text_from_pdf(PDF_PATH)

if not paper:
    print("Failed to read PDF.")
    exit()

print("\nPDF Loaded Successfully")
print(f"Characters Extracted: {len(paper)}")

print("\nStarting CrewAI...\n")

research_crew = get_research_crew()

result = research_crew.kickoff(
    inputs={
        "paper": paper[:1500]   # Change to paper later for full analysis
    }
)

print("\nAnalysis Completed!\n")

save_all_outputs(result)

print("\nFinal Report\n")
print(result.raw)