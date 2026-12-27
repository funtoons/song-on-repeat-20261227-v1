import os

ENTRY = (
    '"Someone Like You" — Adele: 389 headphone plays on night buses since 2022. '
    '"Never mind, I\'ll find someone like you" got me over her — '
    "three years on, the someone like her is her."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
