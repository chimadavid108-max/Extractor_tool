from datetime import datetime
from config import OUTPUT_FILE, APP_NAME
from exception import NoTextProvidedError, ExtractionFailedError
from core.storage import save_results
from core.email_extractor import EmailExtractor
from core.phone_extractor import PhoneExtractor
from ui.display import print_results, line


def collect_text():
    print("  Paste your text. Type END when done:")
    print(line("—"))
    lines = []
    while True:
        ln = input()    
        if ln.strip() == "END":    
            break
        lines.append(ln)
            
    text = "\n".join(lines)
    if not text.strip():
        raise NoTextProvidedError("No text provided.")
    return text
        
        
def run():
    print("\n" + line())
    print(f"  {APP_NAME.upper()}")
    print(line())
    
    email_ex = EmailExtractor()
    phone_ex = PhoneExtractor()
    
    while True:
        try:
            text = collect_text() 
            
            try:
                email = email_ex.extract(text)
                phone = phone_ex.extract(text)
            except Exception as e:
                raise ExtractionFailedError(f"Extraction failed: {e}")
                
            print_results(email, phone)
        
            save_q = input("  💾 Save results? (yes/no): ").strip().lower()
            if save_q in ("y","yes"):
                results = {
                    "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    "source_length": len(text),
                    "emails_found": len(email),
                    "phones_found": len(phone),
                    "emails": email,
                    "phones": phone,
                }
                save_results(OUTPUT_FILE, results)
                print(f"  ✅ Saved to 'extraction.json'.")
                
        except NoTextProvidedError as e:
            print(f"  ⚠️ {e}")
        except ExtractionFailedError as e:
            print(f"  ❌ {e}")
        
        continue_q = input("\n  🔄 Extract from another text? (yes/no): ").strip().lower()
        if continue_q not in ("y", "yes"):
            print("\n  👋 Goodbye.")
            break
        
    
    
    