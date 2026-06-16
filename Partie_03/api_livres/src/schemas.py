from pydantic import BaseModel, Field

class BookBase(BaseModel):
    # Validation : Titre et auteur obligatoires avec au moins 2 caractères
    title: str = Field(..., min_length=2, description="Le titre doit faire au moins 2 caractères.")
    author: str = Field(..., min_length=2, description="L'auteur doit faire au moins 2 caractères.")
    # Contrainte : Année supérieure ou égale à 1900
    year: int = Field(..., ge=1900, description="L'année d'édition ne peut pas être inférieure à 1900.")
    # Contrainte : Note comprise de manière stricte entre 0 et 5
    rating: int = Field(..., ge=0, le=5, description="La note globale doit être comprise entre 0 et 5.")

class BookCreate(BookBase):
    # Schéma pour la création (le client ne fournit pas d'ID).
    pass

class BookResponse(BookBase):
    # Schéma de réponse incluant l'ID généré par la base.
    id: int

    class Config:
        # Pydantic v2 syntaxe pour lire les objets ORM SQLAlchemy directement
        from_attributes = True

class BookStatus(BaseModel):
    #Schéma spécifique pour le endpoint de statut métier.
    id: int
    status: str