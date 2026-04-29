from flask import Flask, jsonify, request
import uuid

app = Flask(__name__)
tasks = {}


@app.route("/")
def index():
    return app.send_static_file("index.html")


@app.route("/tasks", methods=["GET"])
def list_tasks():
    status = request.args.get("status")
    result = list(tasks.values())
    if status:
        result = [task for task in result if task["status"] == status]
    return jsonify(result)


@app.route("/tasks", methods=["POST"])
def create_task():
    data = request.get_json(silent=True) or {}
    if not data.get("title"):
        return jsonify({"error": "title is required"}), 400
    task = {
        "id": str(uuid.uuid4()),
        "title": data["title"],
        "priority": data.get("priority", "medium"),
        "status": data.get("status", "todo"),
    }
    tasks[task["id"]] = task
    return jsonify(task), 201


@app.route("/tasks/<task_id>", methods=["PUT"])
def update_task(task_id):
    task = tasks.get(task_id)
    if not task:
        return jsonify({"error": "Task not found"}), 404
    task.update(request.get_json(silent=True) or {})
    return jsonify(task)


@app.route("/tasks/<task_id>", methods=["DELETE"])
def delete_task(task_id):
    if task_id not in tasks:
        return jsonify({"error": "Task not found"}), 404
    del tasks[task_id]
    return "", 204


if __name__ == "__main__":
    app.run(debug=True)
