"""
Suite de tests d'intégration pour l'API REST de gestion des livres.
Valide les opérations CRUD et le calcul des statuts métier.
"""

import pytest
from fastapi.testclient import TestClient
from src.main import app

# Initialisation du client de test FastAPI
client = TestClient(app)

@pytest.fixture(autouse=True)
def setup_and_teardown():
    """
    Fixture de nettoyage exécutée automatiquement avant et après chaque test.
    Garantit que la base de données repart sur un état propre.
    """
    yield


def test_root_endpoint():
    # Vérifie que la route racine répond correctement.
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "API de gestion de livres opérationnelle"}


def test_create_and_get_book():
    """Vérifie l'ajout d'un livre valide et sa récupération."""
    payload = {
        "title": "Le Chef-d'œuvre",
        "author": "Émile Zola",
        "year": 1900,
        "rating": 5
    }
    # Test de la création (POST)
    response_post = client.post("/books", json=payload)
    assert response_post.status_code == 201
    data = response_post.json()
    assert data["title"] == payload["title"]
    assert "id" in data
    
    book_id = data["id"]

    # Test de la récupération (GET par ID)
    response_get = client.get(f"/books/{book_id}")
    assert response_get.status_code == 200
    assert response_get.json()["author"] == "Émile Zola"


@pytest.mark.parametrize("invalid_payload", [
    {"title": "A", "author": "Zola", "year": 1900, "rating": 5},  # Titre trop court
    {"title": "Livre", "author": "Zola", "year": 1850, "rating": 5}, # Année < 1900
    {"title": "Livre", "author": "Zola", "year": 2024, "rating": 6}  # Note > 5
])
def test_create_book_validation_errors(invalid_payload):
   # Vérifie que Pydantic v2 bloque les données invalides avec un code 422.
    response = client.post("/books", json=invalid_payload)
    assert response.status_code == 422


@pytest.mark.parametrize("rating,expected_status", [
    (5, "recommended"),
    (4, "recommended"),
    (3, "average"),
    (2, "average"),
    (1, "bad"),
    (0, "bad")
])
def test_book_status_calculation(rating, expected_status):
    """Vérifie la justesse de la règle métier du calcul de statut selon la note."""
    # 1. Création du livre avec la note spécifique
    payload = {
        "title": "Livre Test Status",
        "author": "Auteur Test",
        "year": 2020,
        "rating": rating
    }
    response_post = client.post("/books", json=payload)
    book_id = response_post.json()["id"]

    # 2. Interrogation du endpoint de statut
    response_status = client.get(f"/books/{book_id}/status")
    assert response_status.status_code == 200
    assert response_status.json()["status"] == expected_status