from flask_login import UserMixin
from . import db
from .config import config

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True) # primary keys are required by SQLAlchemy
    email = db.Column(db.String(100), unique=True)
    password = db.Column(db.String(100))
    name = db.Column(db.String(1000))

class Server():
    name = None
    description = None
    address = config['address']
    port = None
    active = "Offline"
    process = None
    mainpid = None
    motd = None
    seed = None
    creative = False
    damage = True
    pvp = True
    owner = None
    def __init__(self, name = None, port = None, owner = None):
        self.name = name
        self.port = port
        self.owner = owner
