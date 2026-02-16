import os, requests
from typing import Dict, Any
from dotenv import load_dotenv
load_dotenv()

class RoastGenerator:
    def __init__(self):
        self.url = os.getenv("OLLAMA_URL", "http://localhost:11434")
        self.model = os.getenv("OLLAMA_MODEL", "llama3.1")

    def is_ready(self):
        try:
            return requests.get(self.url + "/api/tags", timeout=2).status_code == 200
        except:
            return False
        
    def generate_roast(self, f: Dict[str, Any]) -> str:
        desc = "\n".join([f"- {k}: {v}" for k,v in f.items()])

        prompt = f"""
    You are a playful comedian roasting a selfie.
    Rules:
    - No protected traits (race, gender, religion, disability, age, body)
    - 1-3 funny lines

    Photo features:
    {desc}

    Roast:
    """

        try:
            r = requests.post(self.url + "/api/generate", json={
                "model": self.model,
                "prompt": prompt,
                "stream": False,
                "options": {"temperature": 0.9}
            }, timeout=30)

            print("OLLAMA STATUS:", r.status_code)
            print("OLLAMA RAW:", r.text)

            return r.json()["response"].strip()

        except Exception as e:
            print("OLLAMA ERROR:", e)
            return "OLLAMA FAILED"

#     def generate_roast(self, f: Dict[str, Any]) -> str:
#         desc = "\n".join([f"- {k}: {v}" for k,v in f.items()])

#         prompt = f"""
# You are a playful comedian roasting a selfie.
# Rules:
# - No protected traits (race, gender, religion, disability, age, body)
# - 1-3 funny lines

# Photo features:
# {desc}

# Roast:
# """

#         try:
#             r = requests.post(self.url + "/api/generate", json={
#                 "model": self.model,
#                 "prompt": prompt,
#                 "stream": False,
#                 "options": {"temperature": 0.9}
#             }, timeout=30)
#             return r.json()["response"].strip()
#         except:
#             return "That selfie has confidence. The lighting… less so."

