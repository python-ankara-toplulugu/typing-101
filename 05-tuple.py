# Tuple with fixed types
from typing import Tuple

def person() -> Tuple[str, int]:
    return ("Alice", 30)

print(person())
