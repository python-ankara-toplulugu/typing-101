# Dict with key/value types
from typing import Dict

def phone_book() -> Dict[str, str]:
    return {"Bob": "123", "Alice": "456"}

print(phone_book())
