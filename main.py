from fastapi import FastAPI
from routes.collaborator_routes import router
from db import engine, Base

# Crear las tablas en la base de datos
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Collaborators API")

app.include_router(router)