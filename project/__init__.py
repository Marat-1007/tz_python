from flask import Flask, Blueprint
from flask_cors import CORS
from flask_mail import Mail

from project.app_config import MailConfig
from project.application import all_routes_bluprint
from project.domain.authorization.jwt_manager import setup_jwt

application_bluprint = Blueprint('application', __name__)
application_bluprint.register_blueprint(all_routes_bluprint)

mail = Mail()


def create_app():
    app = Flask(__name__)
    app.config.from_object(MailConfig)
    app.register_blueprint(application_bluprint, url_prefix='/api')
    setup_jwt(app)
    mail.init_app(app)

    CORS(app)

    return app
