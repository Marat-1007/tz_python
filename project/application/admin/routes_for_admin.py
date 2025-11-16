from flask import Blueprint, request, jsonify
from project.utils.permissions import require_permission
from project.domain.permission.bl_permission import PermissionBl

admin_blueprint = Blueprint('admin', __name__)


@admin_blueprint.route('/roles', methods=['GET'])
@require_permission('roles:manage')
def get_roles():
    try:
        roles = PermissionBl.get_all_roles()
        return jsonify({"status": "success", "data": roles}), 200
    except Exception as e:
        return jsonify({"status": f"error {str(e)}"}), 500


@admin_blueprint.route('/roles/<int:role_id>/permissions', methods=['POST'])
@require_permission('roles:manage')
def add_permission(role_id):
    try:
        data = request.get_json()
        perm = data.get('permission')
        if PermissionBl.add_permission_to_role(role_id, perm):
            return jsonify({"status": "success"}), 200
        return jsonify({"status": "error", "message": "Permission not found"}), 400
    except Exception as e:
        return jsonify({"status": f"error {str(e)}"}), 500
