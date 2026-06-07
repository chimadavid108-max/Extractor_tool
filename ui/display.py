from config import APP_NAME, DIVIDER_WIDTH

def line(char="=", width=DIVIDER_WIDTH):
    return char * width
    
def print_results(email_result, phone_result):
    print("\n" + line())
    print("  🔍 EXTRACTION RESULTS")
    print(line())
    
    print(f"  📧 EMAILS FOUND ({len(email_result)})")
    print(f"  {line('—')}")
    if not email_result:
        print("  None found.")
    else:
        for i, email in enumerate(email_result, 1):
            print(f"  {i}. {email}")
        
        
    print(f"\n  📞 PHONES FOUND ({len(phone_result)})")
    print(f"  {line('—')}")
    if not phone_result:
        print("  None found.")
    else:
        for i, phone in enumerate(phone_result, 1):
            print(f"  {i}. {phone}")
    print("\n" + line("—"))
    print(f"  📊 Summary: {len(email_result)} email(s) and {len(phone_result)} phone(s) extracted")
    print(line())