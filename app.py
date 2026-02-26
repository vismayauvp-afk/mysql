from flask import Flask, render_template
import mysql.connector

app = Flask(__name__)

# Database configuration
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "root",
    "database": "addon"
}


# Home route
@app.route('/')
def home():
    return "Hello"


# Add user
@app.route("/users/add")
def add_user():
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        cursor = conn.cursor()

        sql = "INSERT INTO users (username, email) VALUES (%s, %s)"
        values = ("John", "john@gmail.com")

        cursor.execute(sql, values)
        conn.commit()

        cursor.close()
        conn.close()

        return "User Added Successfully"

    except Exception as e:
        return f"Error: {e}"


# Show all users
@app.route("/users")
def show_users():
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM users")
        data = cursor.fetchall()

        cursor.close()
        conn.close()

        return str(data)

    except Exception as e:
        return f"Error: {e}"


# ✅ Update user email using username
@app.route("/users/update")
def update_user():
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        cursor = conn.cursor()

        sql = "UPDATE users SET email = %s WHERE username = %s"
        values = ("newjohn@gmail.com", "John")

        cursor.execute(sql, values)
        conn.commit()

        cursor.close()
        conn.close()

        return "User Updated Successfully"

    except Exception as e:
        return f"Error: {e}"


if __name__ == "__main__":
    app.run(debug=True)

