import os
from tools import get_nearest_hospital, notify_lhw, translate_to_english

# Mock LLM for the demo if no API key is present
class MockLLM:
    def __init__(self):
        pass
    
    def process(self, english_text):
        """
        Simple keyword-based intent classification for the demo.
        """
        text_lower = english_text.lower()
        
        # Scenario 2: Emergency / Red Flag
        if "hurt" in text_lower and "blurred" in text_lower:
            return {
                "category": "CATEGORY_B",
                "response": "URGENT: Pre-eclampsia symptoms detected (Severe Headache + Blurred Vision). Immediate medical attention required.",
                "reasoning": [
                    "Step 1: Analyzed input text.",
                    "Step 2: Detect keywords 'hurts' and 'blurred'.",
                    "Step 3: Match against Red Flag list (Pre-eclampsia).",
                    "Step 4: Classification -> CATEGORY_B (Emergency)."
                ]
            }
        
        # Scenario 1: General Nutrition
        elif "eat" in text_lower or "food" in text_lower:
            return {
                "category": "CATEGORY_A",
                "response": "Aap ko hari sabzijan (palak, methi), daal, aur anda zaroor khana chahiye. Pani ka istemal ziyada karein. (You should eat green vegetables, lentils, and eggs. Drink plenty of water.)",
                "reasoning": [
                    "Step 1: Analyzed input text.",
                    "Step 2: Detect keyword 'eat'.",
                    "Step 3: Classification -> CATEGORY_A (General Query).",
                    "Step 4: Retrieve nutrition advice."
                ]
            }
            
        else:
             return {
                "category": "CATEGORY_A",
                "response": "Main aap ki baat samajh nahi paaya. Bara-e-karam dobara bataiye. (I didn't understand. Please repeat.)",
                "reasoning": [
                    "Step 1: Analyzed input text.",
                    "Step 2: No specific keywords matched.",
                    "Step 3: Fallback response."
                ]
            }

class Agent:
    def __init__(self):
        # In a real app, initialize OpenAI or Groq client here
        self.llm = MockLLM()
        
    def run(self, urdu_text):
        """
        Main agent loop.
        """
        steps = []
        
        # 1. Translation
        english_text = translate_to_english(urdu_text)
        steps.append(f"Step 1: Translated Urdu to English: '{english_text}'")
        
        # 2. LLM Processing (Intent Classification)
        result = self.llm.process(english_text)
        steps.extend(result["reasoning"])
        
        response_data = {
            "text": result["response"],
            "steps": steps,
            "category": result["category"],
            "emergency_data": None
        }
        
        # 3. Tool Triggering (if Emergency)
        if result["category"] == "CATEGORY_B":
            steps.append("Step 5: RED FLAG DETECTED. Triggering Emergency Protocol.")
            
            # Call Tools
            hospital = get_nearest_hospital("Current Location")
            lhw_status = notify_lhw("Zainab_001")
            
            steps.append(f"Step 6: {lhw_status}")
            steps.append(f"Step 7: Found Hospital: {hospital['name']}")
            
            response_data["emergency_data"] = {
                "hospital": hospital,
                "lhw_status": lhw_status
            }
            
        return response_data
