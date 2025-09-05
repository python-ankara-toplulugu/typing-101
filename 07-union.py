# Union type
from typing import Union

def parse(data: Union[str, int]) -> str:
    return str(data)

print(parse("hi"))
print(parse(42))
