# The Robots Moved In: one-line joke entry.
# Writes the single judged line, exactly as gated, to /output/entry.txt. Stdlib only.
import os

LINE = "The robots moved in politely: my fridge orders milk before I run out, and somehow I'm now asking it whether we're expecting guests."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
