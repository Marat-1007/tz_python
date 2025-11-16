import psycopg2
from psycopg2.extras import RealDictCursor

from project.app_config import settings


class Executor:
    @staticmethod
    def _execute_query(query, params=None, fetchall=False, fetchone=False):  # Метод для выполнения SQL запросов
        con = connection_db()
        try:
            with con.cursor(cursor_factory=RealDictCursor) as cursor:
                if params and isinstance(params,
                                         list):  # Если параметры переданы как список, используем executemany
                    cursor.executemany(query, params)
                else:  # Иначе используем execute
                    if not isinstance(params, tuple):  # Если params не кортеж, преобразуем его в кортеж
                        params = (params,)
                    cursor.execute(query, params or ())

                    # Обработка результатов
                result = None
                if fetchall:
                    result = cursor.fetchall()
                    if result:
                        result = [dict(row) for row in result]
                elif fetchone:
                    result = cursor.fetchone()
                    if result:
                        result = dict(result)

                con.commit()  # Фиксируем изменения В ЛЮБОМ СЛУЧАЕ
                return result
        except:
            con.rollback()
            raise
        finally:
            con.close()


def connection_db():
    dbname = settings.DB_NAME
    user = settings.USER
    password = settings.PASSWORD
    host = settings.HOST_NAME
    try:
        conn = psycopg2.connect(dbname=dbname, user=user, password=password, host=host)
        return conn
    except Exception as e:
        raise RuntimeError(f"Can't establish connection to database: {e}")
