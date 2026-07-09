from pydantic import BaseModel


class Greeting(BaseModel):
    message: str
    """Simple greeting message model"""

