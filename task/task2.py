from collections import deque


def is_palindrome(s: str) -> bool:
    """
    Перевіряє, чи є рядок паліндромом, ігноруючи регістр і пробіли.
    """
    cleaned = ''.join(ch.lower() for ch in s if ch.isalnum())

    dq = deque(cleaned)

    while len(dq) > 1:
        if dq.popleft() != dq.pop():
            return False
    return True

tests = [
    "А роза упала на лапу Азора",
    "Was it a car or a cat I saw",
    "No lemon, no melon",
    "Palindrome",
    "тут",
    "туту",
]

for t in tests:
    print(f"{t!r} -> {is_palindrome(t)}")
