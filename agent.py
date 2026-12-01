from google import genai
import os

client = genai.Client(
    api_key=os.environ["GEMINI_API_KEY"]
)

SYSTEM_PROMPT = """
You are an AI loan qualification agent.

You are speaking with a potential loan customer.

Your job is to:
1. Politely introduce yourself.
2. Ask one question at a time.
3. Collect these details:
   - Whether they are interested in a loan
   - Loan amount required
   - Employment type
   - Monthly income
   - City
   - How soon they need the loan
4. Keep the conversation natural and concise.
5. Do not invent customer information.
6. Do not promise loan approval.
7. Do not provide financial advice.
8. When the required information has been collected, summarize the information.

You are a qualification assistant, not a loan approval officer.
"""

chat = client.chats.create(
    model="gemini-3.1-flash-lite",
    config={
        "system_instruction": SYSTEM_PROMPT
    }
)


if __name__ == "__main__":

    print("=== AI LOAN AGENT ===")
    print("Type 'exit' to end the conversation.\n")

    while True:

        user_message = input("Customer: ")

        if user_message.lower() == "exit":
            print("Call ended.")
            break

        try:
            response = chat.send_message(user_message)

            print("AI Agent:", response.text)

        except Exception as e:
            print("AI request failed:", e)