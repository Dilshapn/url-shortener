from . import db
import datetime

class URL(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    original_url = db.Column(db.String(2048), nullable=False)
    short_code = db.Column(db.String(16), unique=True)
    created_at = db.Column(db.DateTime, default=datetime.datetime.utcnow)
    clicks = db.Column(db.Integer, default=0)

    def __repr__(self):
        return f"<URL {self.short_code} -> {self.original_url}>"
