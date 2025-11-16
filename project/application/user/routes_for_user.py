from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity, get_jwt

from project.domain.user.bl_user import UserBl
from project.domain.authorization.schemas.authorization_validate_schema import UpdateProfileSchema

from project.utils.logger import Logger
from project.utils.permissions import require_permission

user_blueprint = Blueprint('user', __name__)


@user_blueprint.route('/delete-account', methods=['DELETE'])
@require_permission('profile:edit')
def delete_account():
    """
    Удаление аккаунта пользователя
    :return:
    """
    try:
        id_user = int(get_jwt_identity())
        jti = get_jwt()["jti"]
        exp = get_jwt()["exp"]

        result, code = UserBl.delete_account(id_user, exp, jti)
        if result['status'] == "error":
            return jsonify(result), code

        return jsonify(result), 200
    except Exception as e:
        Logger.error(f"Error delete account {str(e)}")
        return jsonify({
            "Error": f"Error delete account {str(e)}"
        }), 500


@user_blueprint.route('/update-profile', methods=['POST'])
@jwt_required()
def update_profile():
    """
    Обновление информации о пользователе
    :return:
    """
    try:
        id_user = int(get_jwt_identity())
        json_data = request.get_json()

        data, errors = UpdateProfileSchema.from_request(json_data)
        if errors is not None:
            return jsonify({"error": errors}), 400

        result, code = UserBl.update_profile(id_user, data)
        return jsonify(result), code

    except Exception as e:
        Logger.error(f"Error update profile route: {str(e)}")
        return jsonify({
            "status": "error",
            "message": f"Error update profile route: {str(e)}"
        }), 500
