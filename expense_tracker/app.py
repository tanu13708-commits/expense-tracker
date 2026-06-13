from flask import Flask, render_template, request
import sqlite3
import matplotlib.pyplot as plt

app = Flask(__name__)

@app.route("/")
def welcome():
    return render_template("index.html")

@app.route("/add", methods=["GET", "POST"])
def add_expense():

    if request.method == "POST":
        amount = request.form["amount"]
        category = request.form["category"]
        description = request.form["description"]
        date = request.form["date"]
        conn=sqlite3.connect('expense.db')
        cursor = conn.cursor()

        cursor.execute(
            """
            INSERT INTO expenses(amount, category, description, date)
            VALUES (?, ?, ?, ?)
            """,
            (amount, category, description, date)
        )

        conn.commit()
        conn.close()
        return "expense added successfully"

    return render_template("add_expense.html")
@app.route("/expenses")
def view_expenses():

    conn = sqlite3.connect("expense.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM expenses")

    expenses = cursor.fetchall()

    conn.close()
    return render_template("expenses.html", expenses=expenses)
@app.route("/delete/<int:id>")
def delete_expense(id):

    conn = sqlite3.connect("expense.db")
    cursor = conn.cursor()

    cursor.execute("DELETE FROM expenses WHERE id = ?", (id,))

    conn.commit()
    conn.close()

    return "Expense deleted successfully"
@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit_expense(id):

    conn = sqlite3.connect("expense.db")
    cursor = conn.cursor()

    # Step 1: Fetch existing data
    cursor.execute("SELECT * FROM expenses WHERE id = ?", (id,))
    expense = cursor.fetchone()

    if request.method == "POST":

        amount = request.form["amount"]
        category = request.form["category"]
        description = request.form["description"]
        date = request.form["date"]

        # Step 2: Update query
        cursor.execute("""
            UPDATE expenses
            SET amount = ?, category = ?, description = ?, date = ?
            WHERE id = ?
        """, (amount, category, description, date, id))

        conn.commit()
        conn.close()

        return "Expense updated successfully"

    conn.close()

    return render_template("edit_expense.html", expense=expense)
@app.route("/dashboard")
def dashboard():

    conn = sqlite3.connect("expense.db")
    cursor = conn.cursor()

    cursor.execute("SELECT amount, category FROM expenses")
    data = cursor.fetchall()

    conn.close()

    total = sum([row[0] for row in data])

    return render_template("dashboard.html", total=total)



if __name__ == "__main__":
    app.run(debug=True)