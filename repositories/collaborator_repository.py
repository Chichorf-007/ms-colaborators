from db import get_db
from models.collaborator_model import Collaborator
from schemas.collaborator_schema import CollaboratorCreate
from typing import List

class CollaboratorRepository:
    def find_all(self, page: int, per_page: int):
        db = next(get_db())
        offset = (page - 1) * per_page
        total = db.query(Collaborator).count()
        data = (
            db.query(Collaborator)
            .offset(offset)
            .limit(per_page)
            .all()
        )
        return [c.__dict__ for c in data], total

    def save_many(self, data: List[CollaboratorCreate]):
        db = next(get_db())
        items = [Collaborator(**item.model_dump()) for item in data]
        db.add_all(items)
        db.commit()
        return {"status": "success", "count": len(items)}

    def remove(self, collaborator_id: int):
        db = next(get_db())
        item = db.query(Collaborator).filter(Collaborator.id == collaborator_id).first()
        if not item:
            raise ValueError("Colaborador no encontrado")
        db.delete(item)
        db.commit()
        return {"deleted": collaborator_id }