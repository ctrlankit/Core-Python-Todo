from datetime import datetime

class Task:
    # Constructor
    def __init__(self, title, description):
        self.title = title
        self.description = description
        self.created_at = datetime.now()
        self.updated_at = datetime.now()
        self.deleted_at = None

    # Convert to dictionary
    def to_dict(self):
        return {
            "title": self.title,
            "description": self.description,
            "created_at": self.created_at,
            "updated_at": self.updated_at,
            "deleted_at": self.deleted_at
        }
