import sys


def main() -> None:
    name = sys.argv[1].strip() if len(sys.argv) > 1 else ""
    if not name:
        name = "world"
    print(f"Hello, {name}!")


if __name__ == "__main__":
    main()
