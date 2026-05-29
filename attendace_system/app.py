from flask import Flask, render_template, request
from database.db import get_db_connection
from utils.camera import capture_faces

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/register', methods=['GET', 'POST'])
def register():

    if request.method == 'POST':

        name = request.form['name']
        department = request.form['department']

        # Capture face images
        image_path = capture_faces(name)

        # Save to database
        conn = get_db_connection()
        cursor = conn.cursor()

        query = """
        INSERT INTO users (name, department, image_path)
        VALUES (%s, %s, %s)
        """

        values = (name, department, image_path)

        cursor.execute(query, values)

        conn.commit()

        cursor.close()
        conn.close()

        return f"{name} Registered Successfully!"

    return render_template('register.html')

if __name__ == '__main__':
    app.run(debug=True)