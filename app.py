from google import genai
from getpass import getpass

print("AI Academic Circular Summarizer")
print("-"*50)

api_key = getpass("Enter Gemini API key: ")

client = genai.Client(api_key=api_key)

circular_text = input("Paste the academic circular:\n")

audience = input("Audience: ")

summary_length = input("Summary length (Short/Medium): ")

prompt = f"""
You are an academic assistant.

Analyze the following academic circular.

Circular:
{circular_text}

Audience:
{audience}

Instructions:
1 Summarize clearly
2 Extract deadlines
3 Extract student actions

Output format:

SUMMARY
- bullet points

IMPORTANT DEADLINES
- date : event

STUDENT ACTIONS
- actions required
"""

response = client.models.generate_content(
model="gemini-2.5-flash",
contents=prompt
)

print("\nOUTPUT")
print("-"*50)
print(response.text)