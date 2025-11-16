from project.domain.permission.dal_permission import PermissionDal


class PermissionBl:
    """
    Права доступа:
    """

    @staticmethod
    def has_permission(id_user: int, permission: str):
        try:
            result = PermissionDal.has_permission(id_user, permission)
            return result
        except:
            raise

    @staticmethod
    def get_all_roles():
        try:
            result = PermissionDal.get_all_roles()
            return result
        except:
            raise

    @staticmethod
    def add_permission_to_role(id_role: int, perm_name: str):
        try:
            result = PermissionDal.add_permission_to_role(id_role, perm_name)
            return result
        except:
            raise
