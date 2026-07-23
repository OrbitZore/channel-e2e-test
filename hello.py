"""A simple greeting module for testing."""

def greet(name: str) -> str:
    """Return a greeting message."""
    return f"Hello, {name}! Welcome to the channel E2E test."

if __name__ == "__main__":
    print(greet("World"))

def farewell(name: str) -> str:
    """Return a farewell message."""
    return f"Goodbye, {name}! See you next time."
