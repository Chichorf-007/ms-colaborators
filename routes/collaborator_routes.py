from fastapi import APIRouter
from controllers.collaborator_controller import CollaboratorController
from schemas.collaborator_schema import CollaboratorCreate
from typing import List

router = APIRouter(prefix="/api/manager/collaborators", tags=["Collaborators"])
controller = CollaboratorController()

@router.get("")
def list_collaborators(page: int = 1):
    return controller.list(page)

@router.post("")
def create_collaborators(data: List[CollaboratorCreate]):
    return controller.create_bulk(data)

@router.delete("/{collaborator_id}")
def delete_collaborator(collaborator_id: int):
    return controller.delete(collaborator_id)
