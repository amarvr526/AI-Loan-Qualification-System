def calculate_score(data):

    score = 0

    if data.get("interested") == "yes":
        score += 20

    loan_amount = data.get("loan_amount")

    if loan_amount is not None and loan_amount <= 1000000:
        score += 20

    employment = data.get("employment_type")

    if employment and employment.lower() in [
        "salaried",
        "self-employed"
    ]:
        score += 20

    income = data.get("monthly_income")

    if income is not None and income >= 30000:
        score += 20

    urgency = data.get("urgency")

    if urgency and urgency.lower() in [
        "immediately",
        "urgent",
        "as soon as possible"
    ]:
        score += 20

    if score >= 80:
        status = "HOT"
    elif score >= 50:
        status = "WARM"
    else:
        status = "COLD"

    return score, status