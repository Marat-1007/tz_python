from project.utils.db_connection import Executor
from project.utils.logger import Logger
from project.domain.db_schemas.users_schema import UsersSchema


class AuthorizationDal(Executor):
    @staticmethod
    def login(email):
        try:
            query = """
                    SELECT * FROM project.users
                    WHERE email = %s 
            """
            result = AuthorizationDal._execute_query(query, email, fetchone=True)

            if result:
                result = UsersSchema(**result)
            return result
        except:
            Logger.error(f"Error login dal\n{locals()}")
            raise

    """
    Регистрация нового пользователя:
    """

    @staticmethod
    def email_exists(email):
        try:
            query = """
                    SELECT id_user FROM project.users
                    WHERE email = %s
            """
            result = AuthorizationDal._execute_query(query, email, fetchone=True)

            if result:
                result = result['id_user']
            return result
        except:
            Logger.error(f"Error email exists dal\n{locals()}")
            raise

    @staticmethod
    def create_user(name, surname, patronymic, pass_hash):
        try:
            query = """
                    INSERT INTO project.users(name, surname, patronymic, pass_hash, created_at)
                    VALUES (%s, %s, %s, %s, current_timestamp)
                    RETURNING id_user
            """
            result = AuthorizationDal._execute_query(query, (name, surname, patronymic, pass_hash), fetchone=True)

            if result:
                result = result['id_user']
            return result
        except:
            Logger.error(f"Error create user dal\n{locals()}")
            raise

    @staticmethod
    def confirm_user(email, id_user):
        try:
            query = """
                    UPDATE project.users
                    SET email = %s
                    WHERE id_user = %s
                    RETURNING id_user
            """
            result = AuthorizationDal._execute_query(query, (email, id_user), fetchone=True)

            if result:
                result = result['id_user']
            return result
        except:
            Logger.error(f"Error confirm user dal\n{locals()}")
            raise
