from review_manager import is_approved
from output_manager import save_output

text = """
Overall Score: 8

Approved
"""

print(is_approved(text))

save_output("review.txt", text)

print("Backend modules working!")