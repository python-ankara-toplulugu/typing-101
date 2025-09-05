# Literal type
from typing import Literal

def move(direction: Literal["left", "right"]) -> None:
    print(f"Moving {direction}")

move("left")
