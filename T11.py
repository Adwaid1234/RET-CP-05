def print_multiplication_table(limit: int = 5) -> None:
    print(f"=== Multiplication Table (1..{limit}) ===")
    for i in range(1, limit + 1):
        row = " | ".join(f"{i}x{j}={i * j:2d}" for j in range(1, limit + 1))
        print(row)


def play_number_guessing_game(secret: int = 7, guesses: list[int] | None = None) -> bool:
    print("\n=== Number Guessing Game ===")
    if guesses is None:
        guesses = [3, 9, 7]
    attempts = 0
    for guess in guesses:
        attempts += 1
        if guess < secret:
            print(f"Attempt {attempts}: {guess} -> Too low")
        elif guess > secret:
            print(f"Attempt {attempts}: {guess} -> Too high")
        else:
            print(f"Attempt {attempts}: {guess} -> Correct! Guessed in {attempts} tries.")
            return True
    print(f"Out of guesses after {attempts} attempts. Secret was {secret}.")
    return False


def is_palindrome(text: str) -> bool:
    cleaned = "".join(ch.lower() for ch in text if ch.isalnum())
    return cleaned == cleaned[::-1]


def count_words(text: str) -> int:
    return len(text.strip().split())


def to_title_case(text: str) -> str:
    return " ".join(word.capitalize() for word in text.strip().split())


def print_price_table(items: list[tuple[str, float, int]]) -> None:
    print("\n=== Price Table ===")
    print(f"{'Item':<18} {'Qty':>5} {'Unit ($)':>10} {'Total ($)':>11}")
    print("-" * 48)
    grand_total = 0.0
    for name, price, qty in items:
        line_total = price * qty
        grand_total += line_total
        print(f"{to_title_case(name):<18} {qty:>5d} {price:>10.2f} {line_total:>11.2f}")
    print("-" * 48)
    print(f"{'Grand Total':<35} {grand_total:>12.2f}")


def run_demo() -> None:
    print_multiplication_table(5)
    play_number_guessing_game(secret=7, guesses=[3, 9, 7])

    print("\n=== String Utilities ===")
    sample_str = "  racecar level up  "
    print(f"Original: {sample_str!r}")
    print(f"Word count: {count_words(sample_str)}")
    print(f"Title case: {to_title_case(sample_str)!r}")
    print(f"Is 'Madam' palindrome?: {is_palindrome('Madam')}")
    print(f"Is 'RET-CP-05' palindrome?: {is_palindrome('RET-CP-05')}")

    catalog = [
        ("  churn alert pack ", 19.99, 2),
        ("retention audit", 49.5, 1),
        ("sms campaign credit", 0.05, 100),
    ]
    print_price_table(catalog)


if __name__ == "__main__":
    run_demo()