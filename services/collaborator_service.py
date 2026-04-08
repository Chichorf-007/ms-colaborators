from repositories.collaborator_repository import CollaboratorRepository
from schemas.collaborator_schema import CollaboratorCreate
from typing import List

class CollaboratorService:
    def __init__(self):
        self.repository = CollaboratorRepository()

    def get_all(self, page: int):
        per_page = 50
        data, total = self.repository.find_all(page, per_page)
        return {
            "current_page": page,
            "data": data,
            "total": total,
            "per_page": per_page,
        }

    def create_bulk(self, data: List[CollaboratorCreate]):
        return self.repository.save_many(data)

    def delete(self, collaborator_id: int):
        return self.repository.remove(collaborator_id)