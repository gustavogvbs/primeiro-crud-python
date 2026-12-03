class Task:
  def __init__(self, id, title, description, status=False):
    self.id = id
    self.title = title
    self.description = description
    self.status = status

  def to_dict(self):
    return {
      "id": self.id,
      "title": self.title,
      "description": self.description,
      "status": self.status
    }

  def update_task(self, params: dict):
    self.title = params.get("title", self.title)
    self.description = params.get("description", self.description)
    self.status = params.get("status", self.status) or self.status