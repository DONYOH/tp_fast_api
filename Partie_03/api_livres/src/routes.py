#Définition des points d'accès (Endpoints) de l'API REST.
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from src.database import get_db
from src import schemas, services

router = APIRouter()

@router.get("/", response_model=dict)
def read_root():
    return {"message": "API de gestion de livres opérationnelle"}

@router.get("/books/top", response_model=List[schemas.BookResponse])
def get_top_rated_books(db: Session = Depends(get_db)):
    # Récupère tous les livres recommandés (Note >= 4)
    return services.get_top_books(db)


@router.get("/books/search", response_model=List[schemas.BookResponse])
def search_books(author: str, db: Session = Depends(get_db)):
    # Filtre les livres par le nom de l'auteur.
    return services.search_books_by_author(db, author)


@router.get("/books", response_model=List[schemas.BookResponse])
def read_books(db: Session = Depends(get_db)):
    """Récupère la liste complète des livres."""
    return services.get_all_books(db)


@router.post("/books", response_model=schemas.BookResponse, status_code=status.HTTP_201_CREATED)
def create_new_book(payload: schemas.BookCreate, db: Session = Depends(get_db)):
    #Ajoute un nouveau livre après validation Pydantic.
    return services.create_book(db, payload)


@router.get("/books/{book_id}", response_model=schemas.BookResponse)
def read_book(book_id: int, db: Session = Depends(get_db)):
    #Récupère un livre spécifique par son identifiant unique.
    db_book = services.get_book_by_id(db, book_id)
    if db_book is None:
        raise HTTPException(status_code=404, detail="Livre introuvable.")
    return db_book


@router.put("/books/{book_id}", response_model=schemas.BookResponse)
def modify_book(book_id: int, payload: schemas.BookCreate, db: Session = Depends(get_db)):
    #Met à jour les données complètes d'un livre existant.
    db_book = services.update_book(db, book_id, payload)
    if db_book is None:
        raise HTTPException(status_code=404, detail="Impossible de modifier : livre introuvable.")
    return db_book


@router.delete("/books/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
def remove_book(book_id: int, db: Session = Depends(get_db)):
    #Supprime un livre de la base de données.
    success = services.delete_book(db, book_id)
    if not success:
        raise HTTPException(status_code=404, detail="Impossible de supprimer : livre introuvable.")
    return None


@router.get("/books/{book_id}/status", response_model=schemas.BookStatus)
def read_book_status(book_id: int, db: Session = Depends(get_db)):
    #Retourne l'ID du livre accompagné de son appréciation métier calculée.
    db_book = services.get_book_by_id(db, book_id)
    if db_book is None:
        raise HTTPException(status_code=404, detail="Livre introuvable pour le calcul du statut.")
    
    status_msg = services.compute_status(db_book)
    return {"id": db_book.id, "status": status_msg}