from flask import Flask, request, jsonify
from models.task import Task

app = Flask(__name__)

# Memória
tasks = []
task_id_control = 0

@app.route("/tasks", methods=["POST"])
def create_task():
  global task_id_control
  data = request.get_json()
  new_task = Task(id=task_id_control, title=data["title"], description=data.get("description", ""))
  task_id_control += 1

  tasks.append(new_task)
  return jsonify({"status": "OK", "statusCode": 201, "task": new_task.to_dict()}), 201


@app.route("/tasks", methods=["GET"])
def get_all_tasks():
  task_list = []
  for task in tasks:
    task_list.append(task.to_dict())

  output = {
    "tasks": task_list,
    "total_tasks": len(task_list),
    "statusCode": 200,
    "status": "OK"
  }
  return jsonify(output)

@app.route("/tasks/<int:id>", methods=["GET"])
def get_task_by_id(id):
  task = None
  for t in tasks:
    if t.id == id:
      task = t.to_dict()

  if task:
    return jsonify({
      "task": task,
      "statusCode": 200,
      "status": "OK"
    })

  return jsonify({
    "message": "Task não encontrada",
    "status": "error",
    "statusCode": 404,
  }), 404


@app.route("/tasks/<int:id>", methods=["PATCH"])
def update_task(id):
  data = request.get_json()
  task = None
  for t in tasks:
    if t.id == id:
      task = t

  if task:
    task.update_task({"title": data["title"], "description": data["description"], "status": data.get("status", None)})
    new_task = task.to_dict()
    return jsonify({
      "task": new_task,
      "statusCode": 20,
      "status": "OK"
    }), 200

  return jsonify({
    "message": "Task não encontrada",
    "status": "error",
    "statusCode": 404,
  }), 404


@app.route("/tasks/<int:id>", methods=["DELETE"])
def delete_task(id):
  task = None
  for t in tasks:
    if t.id == id:
      task = t.to_dict()
      tasks.remove(t)

  if task:
    return jsonify({
      "message": f"Task {task["title"]} removida com sucesso",
      "statusCode": 200,
      "status": "OK"
    })

  return jsonify({
    "message": "Task não encontrada",
    "status": "error",
    "statusCode": 404,
  }), 404


if __name__ == "__main__":
  app.run(debug=True)