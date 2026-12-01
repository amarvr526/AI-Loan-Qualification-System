def create_lead_record(lead, answers, score, status):

    record = {
        "name": lead["name"],
        "phone": lead["phone"],
        "loan_type": lead["loan_type"],
        "interested": answers[
            "Are you currently interested in taking a loan?"
        ],
        "loan_amount": answers[
            "How much loan amount are you looking for?"
        ],
        "employment_type": answers[
            "What is your employment type?"
        ],
        "monthly_income": answers[
            "What is your approximate monthly income?"
        ],
        "location": answers[
            "Which city do you currently live in?"
        ],
        "urgency": answers[
            "How soon do you need the loan?"
        ],
        "lead_score": score,
        "status": status
    }

    return record