from datetime import datetime
from typing import Optional

from pydantic import BaseModel, constr, ValidationError, EmailStr, field_validator

from project.utils.logger import Logger


class RegistrationValidateSchema(BaseModel):
    name: constr(min_length=2)
    surname: constr(min_length=2)
    patronymic: constr(min_length=2)
    password: constr(min_length=8)
    password_repeat: constr(min_length=8)
    email: EmailStr

    @classmethod
    def from_request(cls, json_data):
        try:
            return cls(**json_data), None
        except ValidationError as e:
            errors = [
                {"field": err["loc"][0],
                 "message": err["msg"]}
                for err in e.errors()
            ]
            Logger.error(f"Ошибка валидации при регистрации: {str(e)}")
            return None, errors

    @field_validator("password_repeat")
    def passwords_match(cls, v, values):
        if "password" in values.data and v != values.data["password"]:
            raise ValueError("Пароли не совпадают")
        return v


class LoginValidateSchema(BaseModel):
    email: EmailStr
    password: constr()

    @classmethod
    def from_request(cls, json_data):
        try:
            return cls(**json_data), None
        except ValidationError as e:
            errors = [
                {"field": err["loc"][0],
                 "message": err["msg"]}
                for err in e.errors()
            ]
            Logger.error(f"Ошибка валидации при входе: {str(e)}")
            return None, errors


class UpdateProfileSchema(BaseModel):
    name: constr(min_length=2, strip_whitespace=True)
    surname: constr(min_length=2, strip_whitespace=True)
    patronymic: Optional[constr(min_length=2, strip_whitespace=True)] = None

    @classmethod
    def from_request(cls, json_data):
        try:
            return cls(**json_data), None
        except ValidationError as e:
            errors = [
                {"field": err["loc"][0], "message": err["msg"]}
                for err in e.errors()
            ]
            Logger.error(f"Ошибка валидации при обновлении профиля: {str(e)}")
            return None, errors
