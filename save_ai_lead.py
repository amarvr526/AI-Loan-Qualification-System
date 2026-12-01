from extract_lead import extract_lead_data
from scoring import calculate_score
from database import save_lead


conversation = """
Customer: I need a personal loan.
Customer: Yes, I am interested.
Customer: I need 5 lakh.
Customer: I am salaried.
Customer: My monthly income is 45000.
Customer: I live in Madhugiri.
Customer: I need the loan immediately.
"""


# 1. Extract structured information using Gemini
lead_data = extract_lead_data(conversation)

print("=== EXTRACTED DATA ===")

for key, value in lead_data.items():
    print(f"{key}: {value}")


# 2. Calculate lead score
score, status = calculate_score(lead_data)

print("\n=== QUALIFICATION ===")
print("Lead Score:", score)
print("Lead Status:", status)


# 3. Add information needed by MySQL
record = {
    "name": "Amar",
    "phone": "7259713170",
    "loan_type": "Personal Loan",
    "interested": lead_data["interested"],
    "loan_amount": lead_data["loan_amount"],
    "employment_type": lead_data["employment_type"],
    "monthly_income": lead_data["monthly_income"],
    "location": lead_data["location"],
    "urgency": lead_data["urgency"],
    "lead_score": score,
    "status": status
}


# 4. Save to MySQL
save_lead(record)