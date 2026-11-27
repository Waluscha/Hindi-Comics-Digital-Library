
import sqlite3
import os
from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "comic-library-development-key"

DATABASE = os.path.join(app.instance_path, "comics.db")


# Connect to the database
def get_db_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


# Create database tables
def init_db():
    os.makedirs(app.instance_path, exist_ok=True)

    connection = get_db_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS publishers (
            publisher_id INTEGER PRIMARY KEY AUTOINCREMENT,
            publisher_name TEXT NOT NULL UNIQUE
        )
    """)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS comics (
            comic_id INTEGER PRIMARY KEY AUTOINCREMENT,
            title_hindi TEXT NOT NULL,
            title_english TEXT,
            transliteration TEXT,
            publisher_id INTEGER,
            series TEXT,
            character TEXT,
            issue_number TEXT,
            publication_year INTEGER,
            FOREIGN KEY (publisher_id)
                REFERENCES publishers(publisher_id)
        )
    """)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS physical_copies (
            copy_id INTEGER PRIMARY KEY AUTOINCREMENT,
            comic_id INTEGER NOT NULL,
            condition TEXT,
            purchase_price REAL,
            purchase_date TEXT,
            purchase_source TEXT,
            storage_location TEXT,
            FOREIGN KEY (comic_id)
                REFERENCES comics(comic_id)
        )
    """)

    connection.commit()
    connection.close()


init_db()


# Homepage
@app.route("/")
def home():
    return render_template("index.html")


# Add a new comic
@app.route("/add", methods=["GET", "POST"])
def add_comic():

    if request.method == "POST":

        title_hindi = request.form.get("title_hindi", "").strip()

        if not title_hindi:
            flash("Hindi comic title is required.")
            return redirect(url_for("add_comic"))

        title_english = request.form.get("title_english", "").strip()
        transliteration = request.form.get("transliteration", "").strip()
        publisher = request.form.get("publisher", "").strip()
        series = request.form.get("series", "").strip()
        character = request.form.get("character", "").strip()
        issue_number = request.form.get("issue_number", "").strip()
        year = request.form.get("publication_year", "").strip()

        if year:
            try:
                year = int(year)
            except ValueError:
                flash("Please enter a valid publication year.")
                return redirect(url_for("add_comic"))
        else:
            year = None

        connection = get_db_connection()

        publisher_id = None

        if publisher:
            connection.execute(
                "INSERT OR IGNORE INTO publishers (publisher_name) VALUES (?)",
                (publisher,)
            )

            result = connection.execute(
                "SELECT publisher_id FROM publishers WHERE publisher_name = ?",
                (publisher,)
            ).fetchone()

            publisher_id = result["publisher_id"]

        connection.execute("""
            INSERT INTO comics (
                title_hindi, title_english, transliteration,
                publisher_id, series, character,
                issue_number, publication_year
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            title_hindi, title_english, transliteration,
            publisher_id, series, character,
            issue_number, year
        ))

        connection.commit()
        connection.close()

        flash("Comic added successfully!")
        return redirect(url_for("search_comics"))

    return render_template("add_comic.html")


# Search comics
@app.route("/search")
def search_comics():

    query = request.args.get("q", "").strip()

    connection = get_db_connection()

    comics = connection.execute("""
        SELECT comics.*, publishers.publisher_name
        FROM comics
        LEFT JOIN publishers
        ON comics.publisher_id = publishers.publisher_id
        WHERE
    title_hindi LIKE ?
    OR title_english LIKE ?
    OR transliteration LIKE ?
    OR series LIKE ?
    OR character LIKE ?
    OR publishers.publisher_name LIKE ?
        ORDER BY comic_id DESC
    """, tuple([f"%{query}%"] * 6)).fetchall()

    connection.close()

    return render_template(
        "search.html",
        comics=comics,
        query=query
    )


if __name__ == "__main__":
    app.run(debug=True)
