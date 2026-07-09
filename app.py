
from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# Database Connection
def get_db_connection():
    conn = sqlite3.connect("library.db")
    conn.row_factory = sqlite3.Row
    return conn


# Home Page
@app.route("/")
def home():

    search = request.args.get("search", "")

    conn = get_db_connection()

    if search:
        books = conn.execute(
            "SELECT * FROM books WHERE name LIKE ?",
            ("%" + search + "%",)
        ).fetchall()
    else:
        books = conn.execute(
            "SELECT * FROM books"
        ).fetchall()

    conn.close()

    return render_template(
        "index.html",
        books=books,
        search=search
    )


# Add Book
@app.route("/add", methods=["GET", "POST"])
def add_book():

    if request.method == "POST":

        name = request.form["name"]
        author = request.form["author"]
        publisher = request.form["publisher"]
        price = request.form["price"]
        image = request.form["image"]

        conn = get_db_connection()

        conn.execute("""
        INSERT INTO books(name, author, publisher, price, image)
        VALUES (?, ?, ?, ?, ?)
        """, (name, author, publisher, price, image))

        conn.commit()
        conn.close()

        return redirect("/")

    return render_template("add_book.html")


# Edit Book
@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit_book(id):

    conn = get_db_connection()

    book = conn.execute(
        "SELECT * FROM books WHERE id=?",
        (id,)
    ).fetchone()

    if request.method == "POST":

        name = request.form["name"]
        author = request.form["author"]
        publisher = request.form["publisher"]
        price = request.form["price"]
        image = request.form["image"]

        conn.execute("""
        UPDATE books
        SET name=?, author=?, publisher=?, price=?, image=?
        WHERE id=?
        """, (name, author, publisher, price, image, id))

        conn.commit()
        conn.close()

        return redirect("/")

    conn.close()

    return render_template("edit_book.html", book=book)


# Delete Book
@app.route("/delete/<int:id>")
def delete_book(id):

    conn = get_db_connection()

    conn.execute(
        "DELETE FROM books WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)