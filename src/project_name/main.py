"""Example application entrypoint."""


def build_greeting(name: str) -> str:
    """Return a friendly greeting for the provided name.

    Args:
        name (str): The name to include in the greeting.

    Returns:
        str: A formatted greeting string.
    """
    clean_name = name.strip() or "world"
    return f"Hello, {clean_name}!"


def main() -> None:
    """Run the CLI entrypoint."""
    print(build_greeting("python-uv-boilerplate"))


if __name__ == "__main__":
    main()
