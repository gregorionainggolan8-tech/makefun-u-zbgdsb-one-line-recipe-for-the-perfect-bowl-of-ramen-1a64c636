import os

ENTRY = (
    "Simmer ginger in 400ml chicken stock 5 min, whisk 1 yolk, 15ml mayo, "
    "garlic, 30ml soy-mirin tare, stream stock in for fake tonkotsu, "
    "add thin noodles boiled 90s, roast pork, scallions, chilli oil."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
