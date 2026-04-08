from pydantic import BaseModel
from typing import Optional

class CollaboratorCreate(BaseModel):
    name: str
    email: str
    whatsapp: Optional[str] = None
