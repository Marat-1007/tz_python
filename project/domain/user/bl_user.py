from datetime import datetime

from project.domain.authorization.schemas.authorization_validate_schema import UpdateProfileSchema
from project.domain.user.dal_user import UserDal
from project.utils.logger import Logger


class UserBl:
    """
    Удаление аккаунта пользователя:
    """

    @staticmethod
    def user_is_active(id_user):
        try:
            result = UserDal.user_is_active(id_user)
            if result is None:
                return {
                    "status": "error",
                    "message": "Пользователь не найден"
                }, 404
            if not result:
                return {
                    "status": "error",
                    "message": "Аккаунт уже удалён"
                }, 400
            return {
                "status": "success"
            }, 200
        except:
            Logger.error(f"Error user is active bl")
            raise

    @staticmethod
    def delete_account(id_user, exp, jti):
        try:
            is_active, code = UserBl.user_is_active(id_user)
            if is_active['status'] == 'error':
                return is_active, code

            result = UserDal.delete_account(id_user)
            if not result:
                return {
                    "status": "error",
                    "message": "Не удалось удалить аккаунт"
                }, 500

            blacklist_result = UserBl.add_to_blacklist(jti, id_user, exp)
            if blacklist_result['status'] == "error":
                Logger.warning(f"Не удалось добавить токен {jti} в blacklist при удалении пользователя {id_user}")

            return {
                "status": "success"
            }, 200
        except:
            Logger.error("Error delete account bl")
            raise

    """
    Обновление информации о пользователе:
    """

    @staticmethod
    def update_profile(id_user, model: UpdateProfileSchema):
        try:
            user_data = UserDal.get_user_profile(id_user)
            if not user_data:
                return {
                    "status": "error",
                    "message": "Пользователь не найден"
                }, 404

            if not user_data.is_active:
                return {"status": "error", "message": "Аккаунт деактивирован"}, 403

            # Обновляем профиль
            result = UserDal.update_user_profile(
                id_user, model.name, model.surname, model.patronymic
            )
            if not result:
                return {"status": "error", "message": "Не удалось обновить профиль"}, 500

            return {
                "status": "success",
                "message": "Профиль успешно обновлён",
                "data": {
                    "name": model.name,
                    "surname": model.surname,
                    "patronymic": model.patronymic
                }
            }, 200
        except:
            Logger.error("Error delete account bl")
            raise

    """
    Чёрный список токенов:
    """

    @staticmethod
    def add_to_blacklist(jti: str, user_id: int, exp):
        try:
            expires_at = datetime.fromtimestamp(exp)

            result = UserDal.add_to_blacklist(jti, user_id, expires_at)
            if result is None:
                return {
                    "status": "error",
                    "message": "Не удалось добавить токен в чёрный список"
                }

            return {
                "status": "success",
                "message": "Выход выполнен"
            }
        except:
            Logger.error("Error add to blacklist bl")
            raise
