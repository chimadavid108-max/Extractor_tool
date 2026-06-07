import re

class PhoneExtractor:
    
    _PATTERN = re.compile(
        r"(\+?1[\s\-.])?"       
        r"\(?\d{3}\)?"          # area code
        r"[\s\-.]"              # separator
        r"\d{3}"                # middle block
        r"[\s\-.]"              # separator
        r"\d{4}"                # last block
        r"(?!\d)"               
    )
    
    def extract(self, text):
        seen = set()
        unique = []
        for m in self._PATTERN.finditer(text):
            digits = re.sub(r"\D", "", m.group())
            if len(digits) == 11 and digits[0] == "1":
                digits = digits[1:]
            if len(digits) == 10:
                formatted = f"{digits[:3]}-{digits[3:6]}-{digits[6:]}"
                if formatted not in seen:
                    seen.add(formatted)
                    unique.append(formatted)
        return unique
