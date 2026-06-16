from fastapi import FastAPI
from src.database import engine, Base
from src.routes import router

# Création automatique des tables SQLite au démarrage du script
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Système de Gestion de Livres",
    description="API REST",
    version="1.0.0"
)

# Inclusion globale de l'ensemble de nos routes
app.include_router(router)