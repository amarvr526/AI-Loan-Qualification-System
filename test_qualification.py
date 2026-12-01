import pandas as pd

from qualification import get_questions
from conversation import collect_answers
from scoring import calculate_score
from lead_record import create_lead_record
from database import save_lead

# Read leads
df = pd.read_csv("leads.csv")

# Select first lead
lead = df.iloc[0]

print("=== CALLING LEAD ===")
print("Name:", lead["name"])
print("Phone:", lead["phone"])
print("Loan Type:", lead["loan_type"])

# Get questions
questions = get_questions(lead["loan_type"])

# Collect answers
answers = collect_answers(questions)

# Calculate score
score, status = calculate_score(answers)

# Create structured record
record = create_lead_record(
    lead,
    answers,
    score,
    status
)

print("\n=== FINAL LEAD RECORD ===")

for key, value in record.items():
    print(f"{key}: {value}")

save_lead(record)
