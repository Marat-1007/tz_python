from project.utils.db_connection import Executor
from project.utils.logger import Logger


class PermissionDal(Executor):
    """
    Права доступа:
    """

    @staticmethod
    def has_permission(id_user: int, permission: str):
        try:
            query = """
                SELECT 1
                FROM project.user_roles ur
                JOIN project.role_permissions rp ON ur.id_role = rp.id_role
                JOIN project.permissions p ON rp.id_permission = p.id_permission
                WHERE ur.id_user = %s AND p.name = %s
                LIMIT 1
            """
            result = PermissionDal._execute_query(query, (id_user, permission), fetchone=True)
            return result is not None
        except Exception as e:
            Logger.error(f"Error has_permission: {e}")
            raise

    @staticmethod
    def get_all_roles():
        try:
            query = "SELECT id_role, name, description FROM project.roles"
            return PermissionDal._execute_query(query, fetchall=True)
        except Exception as e:
            Logger.error(f"Error get_all_roles: {e}")
            raise

    @staticmethod
    def add_permission_to_role(id_role: int, perm_name: str):
        try:
            query = """
                INSERT INTO project.role_permissions (id_role, id_permission)
                SELECT %s, id_permission FROM project.permissions WHERE name = %s
                ON CONFLICT DO NOTHING
                RETURNING id_role
            """
            result = PermissionDal._execute_query(query, (id_role, perm_name), fetchone=True)
            return result is not None
        except Exception as e:
            Logger.error(f"Error add_permission_to_role: {e}")
            raise
