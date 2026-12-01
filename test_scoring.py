from scoring import calculate_score

lead = {
    "interested": "yes",
    "loan_amount": 500000,
    "employment_type": "salaried",
    "monthly_income": 45000,
    "location": "Madhugiri",
    "urgency": "immediately"
}

score, status = calculate_score(lead)

print("Lead Score:", score)
print("Lead Status:", status)