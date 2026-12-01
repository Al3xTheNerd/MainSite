from core import db


class ShopApiToken(db.Model):
    owner = db.Column(db.String(1000), primary_key=True)
    token = db.Column(db.String(64), nullable=False, unique=True)
