# Report: Build and Evaluate a Simple GenAI Workflow

## Business Use Case
This project focuses on drafting customer support responses for an e-commerce company. The workflow is designed for customer support agents who receive repetitive written requests from customers, such as delivery issues, return requests, damaged packages, missing items, or refund complaints. The goal of the prototype is to generate a professional first draft that the support agent can review and edit before sending.

This workflow is valuable because support teams spend a large amount of time answering similar questions. A GenAI-based writing assistant can improve response speed, increase consistency, and reduce repetitive writing work. At the same time, some messages are sensitive and still require human judgment.

## Model Choice
I used Gemini through Google AI Studio because it was the recommended option in the assignment and was easy to access for experimentation. I used the Python code generated from Google AI Studio and adapted it into a small reusable workflow. I selected the Gemini 3 Flash Preview model because it was available in my AI Studio environment and worked with the generated API code.

I chose this model mainly because it was fast, easy to test, and suitable for short business writing tasks. I did not compare many different providers in depth, but I did observe that model naming and API compatibility mattered during setup, so using the code generated directly from AI Studio was the most reliable approach.

## Baseline vs. Final Design
The baseline design used a very simple prompt that only asked the model to write a customer support reply. That version often produced responses that were polite, but sometimes too generic. It also did not clearly prevent the model from making assumptions when order details were missing.

The final design used a more structured prompt. I added instructions to keep the response polite and concise, acknowledge the issue, explain next steps clearly, avoid inventing order details, and ask for missing information when necessary. I also added a rule that if the case involved refund threats, fraud claims, or legal escalation, the response should recognize that human review might be needed.

This improved the output in several ways. The final version was more controlled, more consistent, and safer for realistic customer support situations. It performed better on short or unclear customer messages and was more careful in high-risk complaint scenarios.

## Remaining Failures and Need for Human Review
The prototype still has important limits. It does not actually verify order data, refund status, shipment tracking, or account information. It only generates a draft based on the text it receives. Because of this, it may still produce responses that sound reasonable but are incomplete or not fully appropriate for the real situation.

Human review is especially necessary for complaints involving fraud accusations, legal threats, refund disputes, or highly emotional customers. In those cases, tone, policy accuracy, and escalation decisions matter too much to leave fully to the model. Human review is also needed whenever the customer’s message is unclear or includes multiple complicated issues.

## Deployment Recommendation
I would recommend deploying this workflow only as a draft-writing assistant, not as a fully automated customer-facing system. It is useful when the goal is to help support agents write faster and more consistently, but it should not send final responses without review.

The workflow would be safer to deploy under three conditions: first, a human agent reviews every draft before sending; second, the system is connected to company policy or account data if more factual accuracy is needed; third, sensitive cases are automatically flagged for escalation. Under those conditions, this workflow could provide clear business value while keeping risk manageable.