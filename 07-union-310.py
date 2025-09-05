# Union type (Python 3.10+)
def parse(data: str | int) -> str:
    return str(data)

print(parse("hi"))
print(parse(42))
