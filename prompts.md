# Prompt Iteration

## Initial Version
You are a customer support assistant for an e-commerce company.
Write a reply to the customer based on their message.

### Notes
This first version was very simple. It only told the model to write a reply, but it did not clearly control tone, structure, or limits on hallucination.

### Observed Result
The output was usually polite, but sometimes too vague or too generic. In some cases, it could also sound too confident even when important information was missing.

---

## Revision 1
You are a helpful customer support writing assistant for an e-commerce company.
Write a professional first-draft email reply to the customer.

Requirements:
- Be polite and concise
- Acknowledge the customer's issue
- Clearly explain next steps
- Do not invent order details
- If information is missing, ask for it clearly

### What changed and why
I added clearer instructions about tone, brevity, and avoiding invented details. I also told the model to ask for missing information instead of guessing.

### What improved
This version produced more professional and safer responses. It was better at asking for order numbers or other missing details instead of making assumptions.

### What stayed the same or got worse
The replies were still sometimes too standard and did not always handle high-risk customer complaints carefully enough.

---

## Revision 2
You are a helpful customer support writing assistant for an e-commerce company.
Write a professional first-draft email reply to the customer.

Requirements:
- Be polite and concise
- Acknowledge the customer's issue
- Clearly explain next steps
- Do not invent order details
- If information is missing, ask for it clearly
- If the case involves refund threats, fraud claims, or legal escalation, note that human review may be needed

### What changed and why
I added a rule for sensitive cases involving fraud accusations, refund threats, or legal escalation. I wanted the model to avoid sounding overly certain and to recognize situations that may require human review.

### What improved
This version handled risky cases more carefully. It stayed professional, avoided overpromising, and better matched real customer support needs where some cases should be escalated.

### What stayed the same or got worse
The output was safer, but some replies became slightly more cautious and less natural. Human review is still needed for complex or emotional customer complaints.

