from app import database
from datetime import datetime

class logAcesso(database.Model):
    id = database.Column(database.Integer, nullable=False, primary_key=True)
    usuario_ip = database.Column(database.String(100), nullable=False)
    data_acesso = database.Column(database.DateTime, default=datetime.now)
    cargo = database.Column(database.String(100))
    area = database.Column(database.String(100))
    usuario = database.Column(database.String(100))
    senha = database.Column(database.String(200))

