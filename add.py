from flask import Flask, render_template, request
import sqlite3
import uuid

app = Flask(__name__)

# Initialize database
def init_db():
    conn = sqlite3.connect('database.db')
    conn.execute('CREATE TABLE IF NOT EXISTS data (id TEXT, content TEXT)')
    conn.close()

init_db()

# Home page
@app.route('/')
def home():
    return render_template('form.html')

# Submit text/code
@app.route('/submit', methods=['POST'])
def submit():
    content = request.form['content']
    
    # Generate unique token
    token = str(uuid.uuid4())[:6]

    conn = sqlite3.connect('database.db')
    conn.execute("INSERT INTO data VALUES (?, ?)", (token, content))
    conn.commit()
    conn.close()

    return f"""
    <h2>Your Token: {token}</h2>
    <a href='/'>Go Back</a><br>
    <a href='/search'>Retrieve Data</a>
    """

# Search page
@app.route('/search')
def search():
    return render_template('search.html')

# Retrieve data
@app.route('/result', methods=['POST'])
def result():
    token = request.form['token']

    conn = sqlite3.connect('database.db')
    cur = conn.cursor()
    cur.execute("SELECT content FROM data WHERE id=?", (token,))
    data = cur.fetchone()
    conn.close()

    if data:
        return f"<pre>{data[0]}</pre><br><a href='/'>Home</a>"
    else:
        return "No data found"

if __name__ == "__main__":
    app.run(debug=True)
