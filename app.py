from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

conn = sqlite3.connect('notes.db')
c = conn.cursor()

c.execute('''
CREATE TABLE IF NOT EXISTS notes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    content TEXT
)
''')

conn.commit()
conn.close()

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        note = request.form['note']

        conn = sqlite3.connect('notes.db')
        c = conn.cursor()

        c.execute("INSERT INTO notes (content) VALUES (?)", (note,))
        conn.commit()
        conn.close()

        return redirect('/')

    conn = sqlite3.connect('notes.db')
    c = conn.cursor()

    c.execute("SELECT * FROM notes")
    notes = c.fetchall()

    conn.close()

    return render_template('index.html', notes=notes)

if __name__ == '__main__':
    app.run(debug=True)