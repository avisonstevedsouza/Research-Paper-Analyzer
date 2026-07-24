import os
from pdf_report import save_pdf


def save_output(filename, content):
    os.makedirs("output", exist_ok=True)

    path = os.path.join("output", filename)

    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

    print(f"Saved: {path}")


def save_all_outputs(result):

    for task in result.tasks_output:
        name = task.agent.lower().replace(" ", "_")
        save_output(f"{name}.txt", task.raw)

    save_output("final_report.txt", result.raw)

    # Save PDF
    save_pdf(result.raw)