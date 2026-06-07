import re

class EmailExtractor:
    
    _PATTERN = re.compile(
        r"[a-zA-Z0-9_.+\-]+"
        r"@"
        r"[a-zA-Z0-9\-]+"
        r"(?:\.[a-zA-Z0-9\-]+)*"
        r"\."
        r"[a-zA-Z]{2,6}"
    ,re.IGNORECASE)
    
    def extract(self, text):
        m = re.findall(self._PATTERN, text)
        seen = set()
        for email in m:
            seen.add(email.lower())
        return sorted(seen)
