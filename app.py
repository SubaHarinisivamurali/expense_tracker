
from flask import Flask, request, redirect, render_template
from datetime import date

app = Flask(__name__)

expenses = []


@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        title = request.form.get("title", "").strip()
        category = request.form.get("category", "").strip()
        amount = request.form.get("amount", "").strip()
        expense_date = request.form.get("expense_date", "").strip()

        try:
            amount = float(amount)

            if title and category and amount > 0 and expense_date:
                expense = {
                    "title": title,
                    "category": category,
                    "amount": amount,
                    "date": expense_date
                }

                expenses.append(expense)

        except ValueError:
            pass

        return redirect("/")

    total = sum(expense["amount"] for expense in expenses)

    category_totals = {}

    for expense in expenses:
        category = expense["category"]

        if category in category_totals:
            category_totals[category] += expense["amount"]
        else:
            category_totals[category] = expense["amount"]
    monthly_totals = {}

    for expense in expenses:
        month = expense["date"][:7]

        if month in monthly_totals:
            monthly_totals[month] += expense["amount"]
        else:
            monthly_totals[month] = expense["amount"]


    return render_template(
        "index.html",
        expenses=expenses,
        total=total,
        category_totals=category_totals,
        monthly_totals=monthly_totals,
        today=date.today().isoformat()
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
