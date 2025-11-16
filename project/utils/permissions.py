from functools import wraps
from flask_jwt_extended import verify_jwt_in_request, get_jwt_identity
from flask import jsonify
from project.domain.permission.bl_permission import PermissionBl


def require_permission(permission: str):
    def decorator(f):
        @wraps(f)
        def wrapper(*args, **kwargs):
            try:
                verify_jwt_in_request()
                user_id = int(get_jwt_identity())
                if not PermissionBl.has_permission(user_id, permission):
                    return jsonify({"status": "error", "message": "Forbidden"}), 403
                return f(*args, **kwargs)
            except Exception as e:
                return jsonify({"status": "error", "message": f"Unauthorized {str(e)}"}), 401

        return wrapper

    return decorator
