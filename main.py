"""One-line excuse: cat sat on shoes."""
import os

TEXT = "Sorry I'm late: my cat is sitting on both warm shoes, staring like a tiny bouncer who checked the list and decided I'm not leaving."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT + "\n")
    except OSError:
        beside = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(beside, "w", encoding="utf-8") as f:
            f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
