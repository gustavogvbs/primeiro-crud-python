import pytest
import requests

BASE_URL = 'http://127.0.0.1:5000'
task = []

def test_create_task():
  new_task_data = {
    "title": "Nova tarefa de teste",
    "description": "Isso é uma tarefa de teste"
  }
  res = requests.post(f"{BASE_URL}/tasks", json=new_task_data)
  assert res.status_code == 201
  res_json = res.json()
  assert "status" in res_json
  assert "id" in res_json["task"]
  task.append(res_json["task"]["id"])



def test_get_tasks():
  res = requests.get(f"{BASE_URL}/tasks")
  assert res.status_code == 200

def test_get_task_by_id():
  task_id = task[0]
  res = requests.get(f"{BASE_URL}/tasks/{task_id}")
  res_json = res.json()

  assert res.status_code == 200
  assert "id" in res_json["task"]
  assert res_json["task"]["id"] == task_id

def test_update_task():
  if task:
    task_id = task[0]
    payload = {
        "description": "Alterado o teste",
        "title": "teste alterado",
        "status": True
    }
    res = requests.patch(f"{BASE_URL}/tasks/{task_id}", json=payload)
    assert res.status_code == 200

    res_json = res.json()
    assert "task" in res_json
    assert res_json["task"]["title"] == "teste alterado"
    assert res_json["task"]["description"] == "Alterado o teste"
    assert res_json["task"]["status"] == True


def test_delete_task():
  if task:
      task_id = task[0]
      res = requests.delete(f"{BASE_URL}/tasks/{task_id}")

      assert res.status_code == 200
      res_json = res.json()

      assert "message" in res_json
