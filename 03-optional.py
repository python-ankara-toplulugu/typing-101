# Optional type
from typing import Optional

def reverse(text: Optional[str]) -> str:
    if text is None:
        return ""
    return text[::-1]

print(reverse("abc"))
print(reverse(None))
