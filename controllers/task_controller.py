from bson.objectid import (
    ObjectId,
)  ## convert it back into an ObjectId to query MongoDB.
from config.db import db  ## import the database connection
from models.task import Task  ## import the task model
from datetime import datetime  ## import the datetime module
from bson.json_util import dumps  ## produces MongoDB Extended JSON


class task_controller:

    def create_task(self, title, description):
        task = Task(title, description)
        db.tasks.insert_one(task.to_dict())
        return task

    def delete_task(self, task_id):
        task = db.tasks.find_one({"_id": ObjectId(task_id)})
        if task:
            db.tasks.update_one(
                {"_id": ObjectId(task_id)}, {"$set": {"deleted_at": datetime.now()}}
            )
            return dumps(task)
        else:
            return None

    def get_tasks(self):
        tasks = db.tasks.find({"deleted_at": None})
        json_tasks = dumps(tasks)
        return json_tasks

    def get_task_detail(self, task_id):
        task = db.tasks.find_one({"_id": ObjectId(task_id)})
        return dumps(task)

    def update_task(self, task_id, title, description):
        task = db.tasks.find_one({"_id": ObjectId(task_id)})
        if task:
            db.tasks.update_one(
                {"_id": ObjectId(task_id)},
                {
                    "$set": {
                        "title": title,
                        "description": description,
                        "updated_at": datetime.now(),
                    }
                },
            )
            return dumps(task)
        else:
            return None
