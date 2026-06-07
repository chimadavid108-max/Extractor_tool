
import json

def save_results(filepath, result_dict):
    try:
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(result_dict, f, indent=4)
    except IOError as e:
        print(f"  ❌ Failed to save: {e}") 
        