from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

def get_connection():
    conn = sqlite3.connect("sample.db")
    conn.row_factory = sqlite3.Row
    return conn

@app.route("/", methods=["GET", "POST"])
def dashboard():

    conn = get_connection()
    generated_query = ""

    if request.method == "POST":

        table = request.form["table"]

        column = request.form["filter_column"]

        operator = request.form["operator"]

        value = request.form["value"]

        generated_query = (
            f"SELECT * FROM {table} "
            f"WHERE {column} {operator} '{value}'"
        )

    customers = conn.execute(
        "SELECT COUNT(*) FROM customers"
    ).fetchone()[0]

    transactions = conn.execute(
        "SELECT COUNT(*) FROM transactions"
    ).fetchone()[0]

    total_volume = conn.execute(
    """
    SELECT SUM(amount)
    FROM transactions
    """
    ).fetchone()[0]

    success_txns = conn.execute(
    """
    SELECT COUNT(*)
    FROM transactions
    WHERE status='SUCCESS'
    """
    ).fetchone()[0]

    failed_txns = conn.execute(
    """
    SELECT COUNT(*)
    FROM transactions
    WHERE status='FAILED'
    """
    ).fetchone()[0]

    avg_transaction = conn.execute(
    """
    SELECT ROUND(AVG(amount),2)
    FROM transactions
    """
    ).fetchone()[0]

    wallets = conn.execute(
        "SELECT COUNT(*) FROM wallets"
    ).fetchone()[0]

    merchants = conn.execute(
        "SELECT COUNT(*) FROM merchants"
    ).fetchone()[0]

    conn.close()

    return render_template(
        "index.html",
        customers=customers,
        transactions=transactions,
        total_volume=total_volume,
        wallets=wallets,
        merchants=merchants,
        success_txns=success_txns,
        failed_txns=failed_txns,
        avg_transaction=avg_transaction,
        generated_query=generated_query
    )

if __name__ == "__main__":
    app.run(debug=True)