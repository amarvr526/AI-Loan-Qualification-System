from google import genai
import os
import json

client = genai.Client(
    api_key=os.environ["GEMINI_API_KEY"]
)


def extract_lead_data(conversation):

    prompt = f"""
Extract the loan lead information from the conversation below.

Return ONLY valid JSON.

Required fields:
- interested: "yes" or "no"
- loan_amount: number
- employment_type: string
- monthly_income: number
- location: string
- urgency: string

If a value is not available, use null.

Conversation:
{conversation}
"""

    response = client.models.generate_content(
        model="gemini-3.1-flash-lite",
        contents=prompt
    )

    text = response.text.strip()

    # Remove markdown code fences if Gemini adds them
    if text.startswith("```"):
        text = text.replace("```json", "")
        text = text.replace("```", "")
        text = text.strip()

    return json.loads(text)


if __name__ == "__main__":

    conversation = """
    Customer: I need a personal loan.
    Customer: Yes, I am interested.
    Customer: I need 5 lakh.
    Customer: I am salaried.
    Customer: My monthly income is 45000.
    Customer: I live in Madhugiri.
    Customer: I need the loan immediately.
    """

    data = extract_lead_data(conversation)

    print("=== EXTRACTED LEAD ===")

    for key, value in data.items():
        print(f"{key}: {value}")