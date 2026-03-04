from flask import Flask, jsonify, request
import sqlite3
import os

app = Flask(__name__)

# Initialize the SQLite database
def init_db():
    if not os.path.exists('tasks.db'):
        conn = sqlite3.connect('tasks.db')
        c = conn.cursor()
        c.execute('''CREATE TABLE tasks (id INTEGER PRIMARY KEY AUTOINCREMENT, task TEXT NOT NULL)''')
        conn.commit()
        conn.close()

# Route to get all tasks
@app.route('/tasks', methods=['GET'])
def get_tasks():
    conn = sqlite3.connect('tasks.db')
    c = conn.cursor()
    c.execute('SELECT * FROM tasks')
    tasks = [{'id': row[0], 'task': row[1]} for row in c.fetchall()]
    conn.close()
    return jsonify(tasks)

# Route to add a task
@app.route('/tasks', methods=['POST'])
def add_task():
    data = request.get_json()
    task = data.get('task')
    if task:
        conn = sqlite3.connect('tasks.db')
        c = conn.cursor()
        c.execute('INSERT INTO tasks (task) VALUES (?)', (task,))
        conn.commit()
        conn.close()
        return jsonify({'message': 'Task added'}), 201
    return jsonify({'error': 'Task is required'}), 400

# Route to update a task
@app.route('/tasks/<int:id>', methods=['PUT'])
def update_task(id):
    data = request.get_json()
    task = data.get('task')
    if task:
        conn = sqlite3.connect('tasks.db')
        c = conn.cursor()
        c.execute('UPDATE tasks SET task = ? WHERE id = ?', (task, id))
        conn.commit()
        conn.close()
        return jsonify({'message': 'Task updated'}), 200
    return jsonify({'error': 'Task is required'}), 400

# Route to delete a task
@app.route('/tasks/<int:id>', methods=['DELETE'])
def delete_task(id):
    conn = sqlite3.connect('tasks.db')
    c = conn.cursor()
    c.execute('DELETE FROM tasks WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return jsonify({'message': 'Task deleted'})

@app.route('/')
def serve_index():
    return app.send_static_file('index.html')

if __name__ == '__main__':
    init_db()
    app.run(host='0.0.0.0', port=5000, debug=True)