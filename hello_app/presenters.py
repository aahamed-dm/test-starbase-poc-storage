from .models import Greeting


def get_greeting(name: str) -> Greeting:
    """Create a Greeting model with a personalized message."""
    return Greeting(message=f"Hello, {name}!")

