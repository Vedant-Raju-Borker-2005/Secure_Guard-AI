from fastapi import Depends
from typing import Optional
from pydantic import BaseModel

class UserMock(BaseModel):
    id: int = 1
    username: str = "demo_user"

# In a real app we'd decode JWT here
def get_current_user() -> UserMock:
    return UserMock()
