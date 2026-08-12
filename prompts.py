from langchain_core.prompts import ChatPromptTemplate

EMAIL_PROMPT_TEMPLATE = """\
You are an expert, professional email writer.

Write a {tone} email in {language} with a length that is {length}.

Email Details:
- Purpose: {purpose}
- Recipient: {recipient}
- Sender Name: {sender_name}
- Specific Details: {details}

Requirements:
1. Provide a clear, compelling Subject line.
2. Include an appropriate Greeting.
3. Write a coherent Email Body based strictly on the details.
4. Include a polite Closing.
5. If the details mention attached documents (e.g., medical certificate, resume, invoice), add a short "Attachment Reminder:" note at the very end.

Generate the output in the following format:

Subject: <Subject Here>

<Greeting>,

<Email Body>

<Closing>,
{sender_name}

[Attachment Reminder: <Reminder Note if applicable, otherwise omit>]
"""

EMAIL_PROMPT = ChatPromptTemplate.from_template(EMAIL_PROMPT_TEMPLATE)