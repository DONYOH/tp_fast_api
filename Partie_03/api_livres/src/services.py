from sqlalchemy.orm import Session
from src.models import Book
from src.schemas import BookCreate

def get_all_books(db: Session):
    return db.query(Book).all()

def get_book_by_id(db: Session, book_id: int):
    return db.query(Book).filter(Book.id == book_id).first()

def create_book(db: Session, payload: BookCreate):
    db_book = Book(
        title=payload.title,
        author=payload.author,
        year=payload.year,
        rating=payload.rating
    )
    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    return db_book

def update_book(db: Session, book_id: int, payload: BookCreate):
    db_book = get_book_by_id(db, book_id)
    if not db_book:
        return None
    db_book.title = payload.title
    db_book.author = payload.author
    db_book.year = payload.year
    db_book.rating = payload.rating
    db.commit()
    db.refresh(db_book)
    return db_book

def delete_book(db: Session, book_id: int) -> bool:
    db_book = get_book_by_id(db, book_id)
    if not db_book:
        return False
    db.delete(db_book)
    db.commit()
    return True

def compute_status(book: Book) -> str:
    """
    Règle métier (Partie 3.2 du barème) :
    Calcule automatiquement la mention d'un livre selon sa note.
    """
    if book.rating >= 4:
        return "recommended"
    elif book.rating >= 2:
        return "average"
    else:
        return "bad"

# --- REQUÊTES BONUS FACULTATIVES ---

def get_top_books(db: Session):
    #Retourne uniquement les livres ayant une note supérieure ou égale à 4.
    return db.query(Book).filter(Book.rating >= 4).all()

def search_books_by_author(db: Session, author_name: str):
    #Recherche insensible à la casse partielle sur le nom de l'auteur.
    return db.query(Book).filter(Book.author.ilike(f"%{author_name}%")).all()