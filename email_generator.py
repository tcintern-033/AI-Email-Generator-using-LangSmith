from langchain_core.output_parsers import StrOutputParser
from prompts import EMAIL_PROMPT
from llm import get_llm

def generate_email(
    purpose: str,
    recipient: str,
    details: str,
    tone: str = "Professional",
    length: str = "Medium",
    language: str = "English",
    sender_name: str = "Talha Riaz"
) -> str:
    """Combines prompt, model, and parser into an LCEL chain to generate an email."""
    llm = get_llm()
    parser = StrOutputParser()
    
    # LangChain Expression Language (LCEL) chain creation
    chain = EMAIL_PROMPT | llm | parser
    
    response = chain.invoke({
        "purpose": purpose,
        "recipient": recipient,
        "details": details,
        "tone": tone,
        "length": length,
        "language": language,
        "sender_name": sender_name
    })
    
    return response