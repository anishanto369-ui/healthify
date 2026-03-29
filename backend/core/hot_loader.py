import os, time, sys, fitz
sys.path.append(os.path.abspath('.'))
from backend.core.vector_vault import HealthifyVault

vault = HealthifyVault()
print("\n🧹 ENTERPRISE JANITOR: Monitoring 'ingest_vault' for TXT & PDF Laws...")

while True:
    files = [f for f in os.listdir('backend/data/ingest_vault') if f.endswith(('.txt', '.pdf'))]
    for f in files:
        file_path = os.path.join('backend/data/ingest_vault', f)
        text_content = ""
        try:
            if f.endswith('.pdf'):
                doc = fitz.open(file_path)
                for page in doc: text_content += page.get_text()
                print(f"📄 Parsed PDF: {f}")
            else:
                with open(file_path, 'r') as file: text_content = file.read()
            
            # Store the filename in metadata for the "Source Citation"
            vault.add_guideline(doc_id=f, text=text_content, metadata={"source": f})
            print(f"✅ Ingested New Knowledge: {f}")
            os.rename(file_path, os.path.join('backend/data/ingest_vault', f"archived_{f}"))
        except Exception as e:
            print(f"❌ Error processing {f}: {e}")
    time.sleep(5)
