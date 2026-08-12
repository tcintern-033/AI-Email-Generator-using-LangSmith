import os
from dotenv import load_dotenv

# Load environment variables early so LangSmith auto-tracing can initialize
load_dotenv()

from email_generator import generate_email
from utils import save_email_to_file
def main():
    print("=" * 50)
    print(" 📧 AI Email Generator (LangChain Driven)")
    print("=" * 50)

    purpose = input("Enter Purpose (e.g., Leave Application, Meeting Request): ").strip() or "Leave Application"
    recipient = input("Enter Recipient (e.g., Manager, HR, Professor): ").strip() or "Manager"
    tone = input("Select Tone (Professional / Casual / Polite / Confident) [Default: Professional]: ").strip() or "Professional"
    length = input("Select Length (Short / Medium / Detailed) [Default: Medium]: ").strip() or "Medium"
    language = input("Select Language (English / Urdu / Hindi) [Default: English]: ").strip() or "English"
    sender_name = input("Your Name [Default: Talha Riaz]: ").strip() or "Talha Riaz"
    details = input("Enter Specific Details (e.g., Fever for 2 days, attached medical report): ").strip()

    print("\n⏳ Generating email with AI...\n")
    
    try:
        email_output = generate_email(
            purpose=purpose,
            recipient=recipient,
            details=details,
            tone=tone,
            length=length,
            language=language,
            sender_name=sender_name.capitalize()
        )
        
        print("-" * 50)
        print(email_output)
        print("-" * 50)
        
        save_choice = input("\nSave email to file? (y/n): ").strip().lower()
        if save_choice == 'y':
            saved_path = save_email_to_file(purpose, email_output)
            print(f"✅ Saved successfully to: {saved_path}")
            
    except Exception as e:
        print(f"❌ An error occurred: {e}")

if __name__ == "__main__":
    main()