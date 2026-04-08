from services.collaborator_service import CollaboratorService
from schemas.collaborator_schema import CollaboratorCreate
from typing import List

class CollaboratorController:
    def __init__(self):
        self.service = CollaboratorService()

    def list(self, page: int):
        return self.service.get_all(page)

    def create_bulk(self, data: List[CollaboratorCreate]):
        return self.service.create_bulk(data)

    def delete(self, collaborator_id: int):
        return self.service.delete(collaborator_id)