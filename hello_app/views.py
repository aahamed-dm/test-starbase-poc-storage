from fastapi import APIRouter
from .presenters import get_greeting

router = APIRouter()


@router.get("/greet/{name}")
def greet(name: str):
    """Endpoint that returns a personalized greeting."""
    return get_greeting(name).dict()

