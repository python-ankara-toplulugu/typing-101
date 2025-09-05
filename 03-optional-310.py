# Optional type (Python 3.10+)
def reverse(text: str | None) -> str:
    if text is None:
        return ""
    return text[::-1]

print(reverse("abc"))
print(reverse(None))
