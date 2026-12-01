from core import db


class ShopBatch(db.Model):
    id = db.Column(db.String(36), primary_key=True)
    received_at = db.Column(db.Integer, nullable=False)
