from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity, get_jwt

from project.domain.authorization.bl_authorization import AuthorizationBl
from project.domain.authorization.schemas.authorization_validate_schema import RegistrationValidateSchema, \
    LoginValidateSchema
from project.domain.user.bl_user import UserBl

from project.utils.logger import Logger

auth_blueprint = Blueprint('auth', __name__)


@auth_blueprint.route("/register", methods=['POST'])
def register():
    """
    Регистрация пользователя
    :return:
    """
    try:
        json_data = request.get_json()
        data, errors = RegistrationValidateSchema.from_request(json_data)

        if errors is not None:
            return jsonify({"error": errors}), 400

        result = AuthorizationBl.register(data)
        if result["status"] == "error":
            return jsonify(result), 400

        return jsonify(result), 200
    except Exception as e:
        Logger.error(f"Error register {str(e)}")
        return jsonify({
            "Error": f"Error register {str(e)}"
        }), 500


@auth_blueprint.route('/confirm-email', methods=['GET'])
def confirm_email():
    """
    Подтверждение почты
    :return:
    """
    try:
        token = request.args.get('token')

        if not token:
            return jsonify({"error": "Missing token"}), 400

        email, id_user = AuthorizationBl.confirm_token(token)

        if not email:
            return jsonify({"error": "Invalid or expired token"}), 400

        result = AuthorizationBl.confirm_user(email, id_user)
        if result['status'] == "error":
            return jsonify(result), 500

        return jsonify(result), 200
    except Exception as e:
        Logger.error(f"Error register {str(e)}")
        return jsonify({
            "Error": f"Error register {str(e)}"
        }), 500


@auth_blueprint.route('/login', methods=['POST'])
def login():
    """
    Авторизация пользователя
    :return:
    """
    try:
        json_data = request.get_json()
        data, errors = LoginValidateSchema.from_request(json_data)

        if errors is not None:
            return jsonify({"error": errors}), 400

        result, code = AuthorizationBl.login(data)
        return jsonify(result), code
    except Exception as e:
        Logger.error(f"Error login {str(e)}")
        return jsonify({
            "Error": f"Error login {str(e)}"
        }), 500


@auth_blueprint.route('/logout', methods=['POST'])
@jwt_required()
def logout():
    """
    logout
    :return:
    """
    try:
        jti = get_jwt()["jti"]
        exp = get_jwt()["exp"]
        id_user = int(get_jwt_identity())

        result = UserBl.add_to_blacklist(jti, id_user, exp)
        if result['status'] == "error":
            return jsonify(result), 500

        return jsonify(result), 200
    except Exception as e:
        Logger.error(f"Error logout: {e}")
        return jsonify({"status": "error", "message": "Ошибка logout"}), 500
