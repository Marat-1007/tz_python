import os

from flask import render_template
from flask_jwt_extended import create_access_token
from werkzeug.security import check_password_hash, generate_password_hash

from project.domain.authorization.dal_authorization import AuthorizationDal
from project.domain.authorization.schemas.authorization_validate_schema import RegistrationValidateSchema, \
    LoginValidateSchema
from project.domain.user.bl_user import UserBl
from project.utils.logger import Logger
from itsdangerous import URLSafeTimedSerializer
from flask_mail import Message
import project.utils.constants as constants


class AuthorizationBl:
    @staticmethod
    def login(model: LoginValidateSchema):
        try:
            result = AuthorizationDal.login(model.email)
            if not result:
                return {
                    "status": "error",
                    "error": "Invalid email or password"
                }, 401
            if not result.email:
                return {
                    "status": "error",
                    "error": "Email is not confirmed"
                }, 403
            is_active, code = UserBl.user_is_active(result.id_user)
            if is_active['status'] == 'error':
                return is_active, code

            # Проверяем пароль
            if not check_password_hash(result.pass_hash, model.password):
                return {
                    "status": "error",
                    "error": "Invalid email or password"
                }, 401
            # if AdminDAL.find_in_blacklist(result.id_user):
            #     return {
            #         "status": "error",
            #         "error": "Ваш аккаунт находится в черном списке"
            #     }, 401

            access_token = create_access_token(identity=str(result.id_user))
            return {
                "status": "success",
                "access_token": access_token,
                "name": result.name,
                "surname": result.surname,
                "patronymic": result.patronymic
            }, 200
        except:
            Logger.error("Error login dal")
            raise

    """
    Регистрация нового пользователя:
    """

    @staticmethod
    def register(model: RegistrationValidateSchema):
        try:
            if AuthorizationDal.email_exists(model.email):
                return {
                    "status": "error",
                    "message": "This email already exists"
                }

            pwd_hash = generate_password_hash(model.password)
            id_user = AuthorizationDal.create_user(model.name, model.surname, model.patronymic, pwd_hash)
            if not id_user:
                return {
                    "status": "error",
                    "message": "Error create user"
                }
            AuthorizationBl.send_confirmation_email(model.email, id_user)

            return {
                "status": "success"
            }
        except:
            Logger.error("Error register bl")
            raise

    @staticmethod
    def send_confirmation_email(email, id_user):
        try:
            token = AuthorizationBl.generate_token(email, id_user)
            confirm_url = f"{os.getenv('APP_URL')}/api/confirm-email?token={token}"

            msg = Message(
                "Подтвердите ваш email",
                recipients=[email],
                html=render_template(
                    'email_confirmation.html',
                    confirm_url=confirm_url
                )
            )

            from project import mail
            mail.send(msg)
            return True
        except:
            Logger.error(f"Error register bl")
            raise

    @staticmethod
    def generate_token(email, id_user):
        serializer = URLSafeTimedSerializer(os.getenv('SECRET_KEY'))
        return serializer.dumps((email, id_user), salt='email-confirm')

    @staticmethod
    def confirm_token(token, expiration=constants.EMAIL_TOKEN_PERIOD):
        serializer = URLSafeTimedSerializer(os.getenv('SECRET_KEY'))
        try:
            email, id_user = serializer.loads(
                token,
                salt='email-confirm',
                max_age=expiration
            )
        except:
            Logger.error("Error confirm token bl")
            raise
        return email, id_user

    @staticmethod
    def confirm_user(email, id_user):
        try:
            result = AuthorizationDal.confirm_user(email, id_user)
            if not result:
                return {
                    "status": 'error',
                    "message": "Error confirm user"
                }
            return {
                "status": "success",
                "access_token": create_access_token(identity=result)
            }
        except:
            Logger.error("Error confirm user bl")
            raise
