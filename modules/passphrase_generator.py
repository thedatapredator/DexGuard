import secrets

WORDS = [
    "river",
    "falcon",
    "velvet",
    "planet",
    "hammer",
    "forest",
    "shadow",
    "lantern",
    "beacon",
    "harbor",
    "signal",
    "candle"
]

def generate_passphrase():

    phrase = "-".join(
        secrets.choice(WORDS)
        for _ in range(6)
    )

    print("\nGenerated Passphrase:\n")
    print(phrase)
