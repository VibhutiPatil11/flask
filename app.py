from flask import Flask, request, render_template_string
import psycopg2
import os

app = Flask(__name__)

# Get database credentials from Railway environment variables
DB_HOST = os.environ.get("PGHOST")
DB_NAME = os.environ.get("PGDATABASE")
DB_USER = os.environ.get("PGUSER")
DB_PASSWORD = os.environ.get("PGPASSWORD")
DB_PORT = os.environ.get("PGPORT", 5432)  # default PostgreSQL port

# Connect to database
try:
    conn = psycopg2.connect(
        host=DB_HOST,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
        port=DB_PORT
    )
    cursor = conn.cursor()
    print("Database connected successfully!")
except Exception as e:
    print("Error connecting to the database:", e)
    exit()

# Simple HTML form
html_form = """
<h2>Student Marks Form</h2>
<form method="POST">
  Name: <input type="text" name="name" required><br><br>
  Marks: <input type="number" name="marks" required><br><br>
  <input type="submit" value="Submit">
</form>
"""

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        try:
            name = request.form["name"]
            marks = request.form["marks"]
            cursor.execute(
                "INSERT INTO student (name, marks) VALUES (%s, %s)", 
                (name, marks)
            )
            conn.commit()
            return "<h3>Data added successfully!</h3><a href='/'>Go back</a>"
        except Exception as e:
            return f"<h3>Error: {e}</h3><a href='/'>Go back</a>"
    return render_template_string(html_form)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=True)
