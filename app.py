import os
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP

from dotenv import load_dotenv
from flask import Flask, render_template, request
from sqlalchemy.exc import SQLAlchemyError

from models import db, Calculation


# Load environment variables from .env
load_dotenv()

# Create the Flask application
app = Flask(__name__)

# Configure the database connection
app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv(
    "DATABASE_URL",
    "sqlite:///emi_calculator.db"
)

app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# Connect SQLAlchemy to Flask
db.init_app(app)


def calculate_emi(principal, annual_rate, years):
    monthly_rate = annual_rate / Decimal("1200")
    months = years * 12

    if monthly_rate == 0:
        emi = principal / months
    else:
        factor = (Decimal("1") + monthly_rate) ** months

        emi = (
            principal * monthly_rate * factor
            / (factor - Decimal("1"))
        )

    return emi.quantize(
        Decimal("0.01"),
        rounding=ROUND_HALF_UP
    )


@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    total_payment = None
    total_interest = None
    error = None

    if request.method == "POST":
        try:
            principal = Decimal(request.form["amount"])
            annual_rate = Decimal(request.form["rate"])
            years = int(request.form["years"])

            if not principal.is_finite() or not annual_rate.is_finite():
                raise ValueError("Invalid numeric values.")

            if principal <= 0 or annual_rate < 0 or years <= 0:
                raise ValueError("Invalid input values.")

            if principal > Decimal("1000000000") or years > 50:
                raise ValueError("Values exceed allowed limits.")

            result = calculate_emi(
                principal,
                annual_rate,
                years
            )

            months = years * 12

            total_payment = (
                result * months
            ).quantize(
                Decimal("0.01"),
                rounding=ROUND_HALF_UP
            )

            total_interest = (
                total_payment - principal
            ).quantize(
                Decimal("0.01"),
                rounding=ROUND_HALF_UP
            )

            # Create a database record
            calculation = Calculation(
                amount=principal,
                interest_rate=annual_rate,
                duration_years=years,
                monthly_emi=result,
                total_payment=total_payment,
                total_interest=total_interest
            )

            # Save the calculation
            db.session.add(calculation)
            db.session.commit()

        except (ValueError, InvalidOperation, KeyError):
            db.session.rollback()
            error = "Please enter valid loan details."

        except SQLAlchemyError:
            db.session.rollback()
            error = "Unable to save your calculation. Please try again."

    return render_template(
        "index.html",
        result=result,
        total_payment=total_payment,
        total_interest=total_interest,
        error=error
    )


# Create database tables if they do not already exist
with app.app_context():
    db.create_all()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
