"""Optimized + safer: secrets module (cryptographic RNG) instead of random,
string constants instead of hand-typed lists. Drop-in for generate_password()."""
import secrets
import string

LETTERS = string.ascii_letters
NUMBERS = string.digits
SYMBOLS = "!#$%&()*+"


def generate_password() -> str:
    chars = (
        [secrets.choice(LETTERS) for _ in range(secrets.randbelow(3) + 8)]
        + [secrets.choice(SYMBOLS) for _ in range(secrets.randbelow(3) + 2)]
        + [secrets.choice(NUMBERS) for _ in range(secrets.randbelow(3) + 2)]
    )
    secrets.SystemRandom().shuffle(chars)
    return "".join(chars)


if __name__ == "__main__":
    print(generate_password())
