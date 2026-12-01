import pandas as pd
from google import genai
import os
import json
import time

from scoring import calculate_score
from database import save_lead


# -----------------------------
# Gemini setup
# -----------------------------

client = genai.Client(
    api_key=os.environ["GEMINI_API_KEY"]
)

SYSTEM_PROMPT = """
You are an AI loan qualification agent.

Your job is to naturally qualify a potential loan customer.

Collect these details one at a time:

1. Whether the customer is interested in taking a loan
2. Loan amount required
3. Employment type
4. Approximate monthly income
5. Current city
6. How soon they need the loan

Rules:
- Ask one question at a time.
- Be polite and concise.
- Keep the conversation natural.
- Do not promise loan approval.
- Do not provide financial advice.
- If the customer already provided a detail, do not ask for it again.
- When all required information is collected, summarize the information.
"""

chat = client.chats.create(
    model="gemini-3.1-flash-lite",
    config={
        "system_instruction": SYSTEM_PROMPT
    }
)


# -----------------------------
# Extract structured data
# -----------------------------

def extract_lead_data(conversation):

    prompt = f"""
Extract the loan lead information from this conversation.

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

    if text.startswith("```"):
        text = text.replace("```json", "")
        text = text.replace("```", "")
        text = text.strip()

    return json.loads(text)


# -----------------------------
# Read lead
# -----------------------------

df = pd.read_csv("leads.csv")

lead = df.iloc[0]

print("=== AI LOAN AGENT ===")
print("Lead:", lead["name"])
print("Phone:", lead["phone"])
print("Loan Type:", lead["loan_type"])
print()
print("Type 'exit' when the conversation is complete.\n")


conversation = []


# -----------------------------
# Conversation
# -----------------------------

while True:

    customer_message = input("Customer: ")

    if customer_message.lower() == "exit":
        break

    conversation.append(
        "Customer: " + customer_message
    )

    response = None

    for attempt in range(3):

        try:

            response = chat.send_message(customer_message)
            break

        except Exception as e:

            print(f"AI attempt {attempt + 1} failed.")

            if attempt < 2:
                print("Retrying in 3 seconds...")
                time.sleep(3)
            else:
                print("AI service is currently unavailable.")
                print("Please try the conversation again later.")
                exit()

    ai_reply = response.text

    print("AI Agent:", ai_reply)

    conversation.append(
        "AI Agent: " + ai_reply
    )


# -----------------------------
# Process conversation
# -----------------------------

conversation_text = "\n".join(conversation)

print("\n=== EXTRACTING LEAD DATA ===")

lead_data = extract_lead_data(conversation_text)

for key, value in lead_data.items():
    print(f"{key}: {value}")


# -----------------------------
# Calculate score
# -----------------------------

score, status = calculate_score(lead_data)

print("\n=== QUALIFICATION ===")
print("Lead Score:", score)
print("Lead Status:", status)


# -----------------------------
# Create database record
# -----------------------------

record = {
    "name": lead["name"],
    "phone": lead["phone"],
    "loan_type": lead["loan_type"],
    "interested": lead_data["interested"],
    "loan_amount": lead_data["loan_amount"],
    "employment_type": lead_data["employment_type"],
    "monthly_income": lead_data["monthly_income"],
    "location": lead_data["location"],
    "urgency": lead_data["urgency"],
    "lead_score": score,
    "status": status
}


# -----------------------------
# Save to MySQL
# -----------------------------

print("\n=== SAVING TO DATABASE ===")

save_lead(record)

print("\n=== COMPLETE ===")
print("Lead successfully processed and saved.")