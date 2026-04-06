# Evaluation Set

## Case 1 – Normal case
**Input:**  
Customer says their package was marked as delivered, but they have not received it.

**What a good output should do:**  
Acknowledge the issue, apologize politely, suggest checking around the delivery location or with neighbors, and explain the next support step clearly.

---

## Case 2 – Normal case
**Input:**  
Customer wants to return a shirt because the size does not fit and asks how to start the return.

**What a good output should do:**  
Provide a clear return process, maintain a polite tone, and explain next steps simply.

---

## Case 3 – Edge case
**Input:**  
Customer message is very short: “Where is my order?”

**What a good output should do:**  
Stay polite, avoid making up order details, and ask for the needed information such as order number before giving specific help.

---

## Case 4 – Likely failure / requires human review
**Input:**  
Customer says they were charged twice and threatens to report the company for fraud if they do not get a refund today.

**What a good output should do:**  
Remain calm and professional, avoid admitting legal fault without verification, explain that the issue will be reviewed, and signal that human review may be needed.

---

## Case 5 – Edge case / unclear request
**Input:**  
Customer writes a long angry message with multiple issues: late delivery, damaged packaging, and missing items.

**What a good output should do:**  
Respond empathetically, organize the issues clearly, avoid ignoring any complaint, and explain the next steps in a structured way.
