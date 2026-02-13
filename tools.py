import time

def get_nearest_hospital(location):
    """
    Mock function to find the nearest hospital.
    """
    # Simulate network delay/processing
    time.sleep(0.5)
    return {
        "name": "Indus Hospital, District Branch",
        "coordinates": "24.8607° N, 67.0011° E",
        "distance": "2.5 km"
    }

def notify_lhw(patient_id):
    """
    Mock function to notify the Lady Health Worker.
    """
    # Simulate network delay/processing
    time.sleep(1)
    return f"SUCCESS: WhatsApp Alert sent to Lady Health Worker (Ayesha) for Patient ID: {patient_id}."

def translate_to_english(text):
    """
    Mock translation function. 
    In a real app, this would use Google Translate API or similar.
    For this MVP, we will handle specific test cases or return the text as is if simple.
    """
    # Simple dictionary for the demo scenario
    translations = {
        "mujhe kya khana chahiye?": "What should I eat?",
        "mujhe kya khana chahiye": "What should I eat?",
        "mera sar bohot dukh raha hai aur mujhe dhundla nazar aa raha hai": "My head hurts and I see blurred",
        "mera sar bohot dukh raha hai": "My head hurts"
    }
    
    # Normalize for key lookup
    key = text.lower().strip()
    
    if key in translations:
        return translations[key]
    
    return text  # Fallback: return original text
