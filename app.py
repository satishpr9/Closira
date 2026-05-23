import json
import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

# Load SOP
with open("sop.json", "r") as f:
    sop = json.load(f)

# Store lead data
lead_data = {}

# Escalation keywords
escalation_words = [
    "angry",
    "terrible",
    "refund",
    "complaint",
    "bad service"
]

def should_escalate(user_message):
    for word in escalation_words:
        if word in user_message.lower():
            return True
    return False

def ask_ai(user_message):

    system_prompt = f"""
    You are an AI customer support assistant.

    STRICT RULES:
    - Answer ONLY from SOP
    - Never make up information
    - If information is missing, say:
      'I will escalate this to a human agent.'
    - Be polite and professional

    SOP:
    {json.dumps(sop, indent=2)}
    """

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": user_message
            }
        ],
        temperature=0
    )

    return response.choices[0].message.content

print("=== Closira AI Support Bot ===")

while True:

    user = input("\nCustomer: ")

    if user.lower() == "exit":
        break

    # Escalation detection
    if should_escalate(user):
        print("\nAI: I’m escalating this conversation to a human support agent.")
        continue

    # AI response
    reply = ask_ai(user)

    print("\nAI:", reply)

# Lead qualification
print("\n--- Lead Qualification ---")

lead_data["business_type"] = input("Business Type: ")
lead_data["team_size"] = input("Team Size: ")
lead_data["current_tools"] = input("Current Tools: ")

# Final Summary
print("\n--- Conversation Summary ---")

print(f"""
Customer Intent:
General enquiry about clinic services

Lead Details:
{lead_data}

Escalation:
No

Next Action:
Send booking link
""")