# Protocol example
from typing import Protocol

class SupportsSpeak(Protocol):
    def speak(self) -> str: ...

class Dog:
    def speak(self) -> str:
        return "Woof!"

def greet_animal(animal: SupportsSpeak):
    print(f"The animal says: {animal.speak()}")

greet_animal(Dog())
