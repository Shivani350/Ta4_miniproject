from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
# Enabling CORS allows your frontend to talk to this backend
CORS(app)

# In-memory database (Resets when server restarts)
tasks = []
counter = 1

@app.route('/tasks', methods=['GET'])
def get_tasks():
    """Returns all tasks currently in the list."""
    return jsonify(tasks)

@app.route('/tasks', methods=['POST'])
def add_task():
    """Adds a new task with all the new fields."""
    global counter
    data = request.json
    
    # Validation: Ensure required fields are present
    if not all(k in data for k in ('title', 'date', 'time')):
        return jsonify({'error': 'Missing required task information'}), 400

    task = {
        'id': counter,
        'title': data['title'],
        'date': data['date'],
        'time': data['time'],
        'extra': data.get('extra', 'No extra requirements provided.'),
        'completed': False
    }
    
    tasks.append(task)
    counter += 1
    return jsonify(task), 201

@app.route('/tasks/<int:task_id>', methods=['PUT'])
def toggle_task(task_id):
    """Toggles completion status between True and False."""
    for task in tasks:
        if task['id'] == task_id:
            task['completed'] = not task['completed']  # This toggles the status
            return jsonify(task)
    return jsonify({'error': 'Task not found'}), 404

@app.route('/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    """Removes a task from the list."""
    global tasks
    tasks = [t for t in tasks if t['id'] != task_id]
    return jsonify({'message': 'Task deleted', 'id': task_id})

if __name__ == '__main__':
    # Run on port 5000 by default
    app.run(debug=True, port=5000)