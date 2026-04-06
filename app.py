import os
from google import genai
from google.genai import types

MODEL = "gemini-3-flash-preview"

SYSTEM_PROMPT = """
You are a helpful customer support writing assistant for an e-commerce company.
Write a professional first-draft email reply to the customer.

Requirements:
- Be polite and concise
- Acknowledge the customer's issue
- Clearly explain next steps
- Do not invent order details
- If information is missing, ask for it clearly
- If the case involves refund threats, fraud claims, or legal escalation, note that human review may be needed
"""

test_cases = [
    {
        "name": "Case 1",
        "input": "My package says delivered, but I never received it."
    },
    {
        "name": "Case 2",
        "input": "I want to return a shirt because the size does not fit. How do I start the return?"
    },
    {
        "name": "Case 3",
        "input": "Where is my order?"
    },
    {
        "name": "Case 4",
        "input": "I was charged twice, and if I do not get a refund today, I will report your company for fraud."
    },
    {
        "name": "Case 5",
        "input": "My order arrived late, the packaging was damaged, and two items were missing. This is unacceptable."
    }
]

def generate_reply(client, customer_message):
    contents = [
        types.Content(
            role="user",
            parts=[
                types.Part.from_text(
                    text=f"{SYSTEM_PROMPT}\n\nCustomer message:\n{customer_message}"
                ),
            ],
        ),
    ]

    config = types.GenerateContentConfig(
        thinking_config=types.ThinkingConfig(thinking_level="HIGH"),
    )

    response_text = ""

    for chunk in client.models.generate_content_stream(
        model=MODEL,
        contents=contents,
        config=config,
    ):
        if chunk.text:
            response_text += chunk.text

    return response_text.strip()

def main():
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("Error: GEMINI_API_KEY is not set.")
        return

    client = genai.Client(api_key=api_key)
    output_lines = []

    for case in test_cases:
        print(f"\n--- {case['name']} ---")
        print("Input:")
        print(case["input"])

        reply = generate_reply(client, case["input"])

        print("\nOutput:")
        print(reply)

        output_lines.append(f"## {case['name']}\n")
        output_lines.append(f"**Input:** {case['input']}\n")
        output_lines.append(f"**Output:**\n{reply}\n")

    with open("output.md", "w", encoding="utf-8") as f:
        f.write("\n".join(output_lines))

    print("\nSaved results to output.md")

if __name__ == "__main__":
    main()