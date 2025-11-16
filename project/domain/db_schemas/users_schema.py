from datetime import datetime
from typing import Optional

from pydantic import BaseModel, constr, ValidationError, EmailStr


class UsersSchema(BaseModel):
    id_user: int
    name: str
    surname: str
    patronymic: Optional[str]
    pass_hash: str
    email: EmailStr
    created_at: datetime
    is_active: bool
    pass
