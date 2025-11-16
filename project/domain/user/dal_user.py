from project.utils.db_connection import Executor
from project.utils.logger import Logger
from project.domain.db_schemas.users_schema import UsersSchema


class UserDal(Executor):
    """
    Удаление аккаунта пользователя:
    """

    @staticmethod
    def user_is_active(id_user):
        try:
            query = """
                    SELECT is_active FROM project.users
                    WHERE id_user = %s
            """
            result = UserDal._execute_query(query, id_user, fetchone=True)

            if result is not None:
                result = result['is_active']
            return result
        except:
            Logger.error(f"Error user is active dal\n{locals()}")
            raise

    @staticmethod
    def delete_account(id_user):
        try:
            query = """
                    UPDATE project.users
                    SET is_active = false
                    WHERE id_user = %s
                    RETURNING id_user
            """
            result = UserDal._execute_query(query, id_user, fetchone=True)

            if result:
                result = result['id_user']
            return result
        except:
            Logger.error(f"Error delete account dal\n{locals()}")
            raise

    """
    Обновление информации о пользователе:
    """

    @staticmethod
    def get_user_profile(id_user):
        try:
            query = """
                SELECT *
                FROM project.users
                WHERE id_user = %s
            """
            result = UserDal._execute_query(query, id_user, fetchone=True)

            if result:
                result = UsersSchema(**result)
            return result
        except Exception as e:
            Logger.error(f"Error get user profile dal\n{locals()}")
            raise

    @staticmethod
    def update_user_profile(id_user, name, surname, patronymic):
        try:
            query = """
                UPDATE project.users
                SET name = %s, surname = %s, patronymic = %s
                WHERE id_user = %s AND is_active = true
                RETURNING id_user
            """
            result = UserDal._execute_query(
                query, (name, surname, patronymic, id_user), fetchone=True
            )
            return result is not None
        except Exception as e:
            Logger.error(f"Error update user profile dal\n{locals()}")
            raise

    """
    Чёрный список токенов:
    """

    @staticmethod
    def is_token_blacklisted(jti: str):
        try:
            query = """
                SELECT 1 FROM project.token_blacklist
                WHERE jti = %s
            """
            result = UserDal._execute_query(query, jti, fetchone=True)
            return result is not None
        except Exception as e:
            Logger.error(f"Error check blacklist dal: {e}")
            raise

    @staticmethod
    def add_to_blacklist(jti: str, user_id: int, expires_at):
        try:
            query = """
                INSERT INTO project.token_blacklist (jti, user_id, expires_at)
                VALUES (%s, %s, %s)
                ON CONFLICT (jti) DO NOTHING
                RETURNING jti
            """
            result = UserDal._execute_query(query, (jti, user_id, expires_at), fetchone=True)
            if result:
                result = result['jti']
            return result
        except Exception as e:
            Logger.error(f"Error add to blacklist dal: {e}")
            raise
