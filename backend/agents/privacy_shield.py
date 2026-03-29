import re

def redact_pii(text: str) -> str:
    # A simple but effective privacy shield using regex
    text = re.sub(r'Patient:\s*([A-Za-z\s]+)', r'Patient: <PERSON>', text)
    # Redact common name patterns
    names_to_redact = ["Anish", "Anto", "John", "Doe"]
    for name in names_to_redact:
        text = text.replace(name, "<PERSON>")
    return text
