import re

class SafetyFilter:
    BAD = ["retard","nazi","slut","whore","fag","dyke","nigger","bitch"]

    def is_safe(self, text):
        t = text.lower()
        return not any(w in t for w in self.BAD)