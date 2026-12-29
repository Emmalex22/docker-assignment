from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import Numeric
from sqlalchemy.sql import func

db = SQLAlchemy()

class Calculation(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    amount = db.Column(Numeric(15, 2), nullable=False)

    interest_rate = db.Column(Numeric(6, 3), nullable=False)

    duration_years = db.Column(db.Integer, nullable=False)

    monthly_emi = db.Column(Numeric(15, 2), nullable=False)

    total_payment = db.Column(Numeric(15, 2), nullable=False)

    total_interest = db.Column(Numeric(15, 2), nullable=False)

    created_at = db.Column(
        db.DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )
