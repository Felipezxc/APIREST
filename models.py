from pydantic import BaseModel
from datetime import datetime

class User(BaseModel):
    id: int
    name: str
    updated_at: datetime
