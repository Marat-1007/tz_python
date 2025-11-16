from flask_jwt_extended import JWTManager
from flask import jsonify
from datetime import timedelta
import os
from dotenv import load_dotenv

import project.utils.constants as constants
from project.domain.user.dal_user import UserDal

load_dotenv()

jwt = JWTManager()


def setup_jwt(app):
    app.config['JWT_SECRET_KEY'] = os.getenv('SECRET_KEY')
    app.config['JWT_ACCESS_TOKEN_EXPIRES'] = timedelta(hours=constants.JWT_TOKEN_PERIOD)

    jwt.init_app(app)

    # Callbacks для кастомизации ответов
    @jwt.expired_token_loader
    def expired_token_callback(jwt_header, jwt_payload):
        return jsonify({
            'status': 'error',
            'message': f'Token has expired: {jwt_header}, {jwt_payload}'
        }), 401

    @jwt.invalid_token_loader
    def invalid_token_callback(error):
        return jsonify({
            'status': 'error',
            'message': f'Invalid token: {error}'
        }), 401

    @jwt.unauthorized_loader
    def missing_token_callback(error):
        return jsonify({
            'status': 'error',
            'message': f'Authorization required: {error}'
        }), 401

    # === BLACKLIST: Проверка отозванных токенов ===
    @jwt.token_in_blocklist_loader
    def check_if_token_revoked(jwt_header, jwt_payload):
        jti = jwt_payload.get("jti")
        if not jti:
            return True  # Если jti нет — считаем отозванным
        return UserDal.is_token_blacklisted(jti)

    @jwt.revoked_token_loader
    def revoked_token_callback(jwt_header, jwt_payload):
        return jsonify({
            'status': 'error',
            'message': 'Token has been revoked'
        }), 401

    # === ДОБАВЛЕНИЕ jti ПРИ СОЗДАНИИ ТОКЕНА ===
    @jwt.additional_claims_loader
    def add_jti_to_token(identity):
        import uuid
        return {"jti": str(uuid.uuid4())}
