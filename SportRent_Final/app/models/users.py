from beanie import Document
from pydantic import EmailStr
from typing import Optional

class User(Document):
    email: EmailStr
    password_hash: str
    full_name: str
    phone: Optional[str] = None

    class Settings:
        name = "users"
