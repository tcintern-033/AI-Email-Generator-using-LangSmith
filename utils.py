import os
from datetime import datetime

def save_email_to_file(purpose: str, content: str, output_dir: str = "generated_emails") -> str:
    """Saves the generated email to a markdown file inside output_dir."""
    os.makedirs(output_dir, exist_ok=True)
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    clean_purpose = purpose.lower().replace(" ", "_")
    filename = f"{clean_purpose}_{timestamp}.md"
    filepath = os.path.join(output_dir, filename)
    
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)
        
    return filepath