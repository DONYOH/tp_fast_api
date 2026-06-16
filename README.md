# API Gestion de Livres — Spécifications et Documentation (Partie 03)

Cette application est une API REST complète dédiée à la gestion d'une collection de livres. Elle a été développée avec le framework FastAPI, s'appuie sur Pydantic v2 pour une validation stricte des données entrantes, et assure la persistance des données dans une base locale SQLite via l'ORM SQLAlchemy (style moderne 2.0).

---

## Lancement Rapide et Déploiement Local

### 1. Prérequis environnementaux
Assurez-vous que votre environnement virtuel est bien généré et actif (.venv affiché dans le terminal). 

### 2. Accéder au répertoire du projet
Positionnez-vous précisément dans le dossier de l'API (indispensable pour que le serveur trouve les modules et le fichier de dépendances) :
```powershell
cd Partie_03/api_livres/

pip install -r requirements.txt

python -m uvicorn src.main:app --reload
