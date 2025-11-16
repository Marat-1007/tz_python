from flask import Blueprint

from project.application.authorization.routes_for_authorization import auth_blueprint
from project.application.admin.routes_for_admin import admin_blueprint
from project.application.user.routes_for_user import user_blueprint

all_routes_bluprint = Blueprint('all_routes_bluprint', __name__)

all_routes_bluprint.register_blueprint(auth_blueprint)
all_routes_bluprint.register_blueprint(admin_blueprint, url_prefix='/admin')
all_routes_bluprint.register_blueprint(user_blueprint)
