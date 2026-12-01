import mysql.connector


def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="ai_agent",
        password="ai_agent123",
        database="loan_ai"
    )


def save_lead(record):

    connection = get_connection()
    cursor = connection.cursor()

    query = """
    INSERT INTO leads (
        name,
        phone,
        loan_type,
        loan_amount,
        employment_type,
        monthly_income,
        location,
        interested,
        lead_score,
        status,
        urgency
    )
    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """

    values = (
        str(record["name"]),
        str(record["phone"]),
        str(record["loan_type"]),
        float(record["loan_amount"]),
        str(record["employment_type"]),
        float(record["monthly_income"]),
        str(record["location"]),
        record["interested"].lower() == "yes",
        int(record["lead_score"]),
        str(record["status"]),
        str(record["urgency"])
    )

    cursor.execute(query, values)

    connection.commit()

    cursor.close()
    connection.close()

    print("Lead saved to MySQL!")