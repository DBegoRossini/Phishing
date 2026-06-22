from api.app import database, app
from api.app.models import logAcesso

with app.app_context():
    database.create_all()