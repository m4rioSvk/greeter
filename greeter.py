"""A simple CLI greeter utility."""

import sys


def greet(name: str) -> str:
    """Return a greeting message for the given name."""
    if not name.strip():
        raise ValueError("Name cannot be empty")
    return f"Hello, {name}! Welcome aboard."


def main():
    if len(sys.argv) < 2:
        print("Usage: python greeter.py <name>")
        sys.exit(1)
    name = sys.argv[1]
    print(greet(name))


if __name__ == "__main__":
    main()
