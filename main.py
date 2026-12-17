import os

LINE = (
    "I kept you asleep on purpose: you drooled on my face all night, "
    "flipped me for 'the cold side,' then acted like I work for you."
)
assert 1 <= len(LINE) <= 160

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
