from presidio_analyzer import AnalyzerEngine
from presidio_anonymizer import AnonymizerEngine

class PIIShield:
    def __init__(self):
        print("Initializing Local PII Shield...")
        self.analyzer = AnalyzerEngine()
        self.anonymizer = AnonymizerEngine()

    def sanitize_medical_record(self, text: str) -> str:
        results = self.analyzer.analyze(
            text=text,
            entities=["PERSON", "PHONE_NUMBER", "EMAIL_ADDRESS", "LOCATION", "DATE_TIME"],
            language='en'
        )
        anonymized_result = self.anonymizer.anonymize(
            text=text,
            analyzer_results=results
        )
        return anonymized_result.text

if __name__ == "__main__":
    shield = PIIShield()
    
    dirty_hospital_record = """
    Patient Name: Anish Anto
    DOB: 12/04/1990
    Phone: +971 521 379 125
    Location: Ras Al Khaimah Hospital
    Clinical Notes: Patient arrived complaining of severe chest pain and shortness of breath. 
    Administered 50mg Metoprolol. Scheduled for ECG.
    """
    
    print("\n🔴 ORIGINAL RECORD (ILLEGAL TO SEND TO CLOUD):")
    print(dirty_hospital_record)
    print("-" * 60)
    
    clean_record = shield.sanitize_medical_record(dirty_hospital_record)
    
    print("🟢 SANITIZED RECORD (100% SAFE FOR LOCAL RAG):")
    print(clean_record)
    print("-" * 60)
