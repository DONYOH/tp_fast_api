# 1. Quelle est la différence entre programmation procédurale et programmation orientée objet ?

- **Programmation procédurale** : le programme est organisé autour de fonctions et de procédures qui manipulent des données.
- **Programmation orientée objet (POO)** : le programme est organisé autour d’objets qui regroupent données (attributs) et comportements (méthodes).

# 2. Expliquez la différence entre une classe et un objet.

- Une **classe** est un modèle ou un plan définissant les caractéristiques et comportements.
- Un **objet** est une instance concrète créée à partir d’une classe.

# 3. Quelle est la différence entre un attribut et une méthode ?

- Un **attribut** est une donnée stockée dans un objet.
- Une **méthode** est une fonction définie dans une classe qui décrit une action ou un comportement de l’objet.

# 4. À quoi servent `__init__` et `self` dans une classe Python ?

- `__init__` est le constructeur appelé automatiquement lors de la création d’un objet pour initialiser ses attributs.
- `self` représente l’instance courante de l’objet et permet d’accéder à ses attributs et méthodes.

# 5. Quelle est la différence entre un module Python et un package Python ?

- Un **module** est un fichier Python (`.py`) contenant du code.
- Un **package** est un répertoire regroupant plusieurs modules (et éventuellement des sous-packages).

# 6. Citez les quatre opérations CRUD et la méthode HTTP associée à chacune.

| Opération CRUD | Méthode HTTP |
|---------------|-------------|
| Create        | `POST`      |
| Read          | `GET`       |
| Update        | `PUT` ou `PATCH` |
| Delete        | `DELETE`    |

# 7. Dans une API structurée, expliquez le rôle des fichiers `schemas.py`, `services.py` et `models.py`.

- **`models.py`** : définit les modèles de données et la structure de la base de données.
- **`schemas.py`** : définit les schémas de validation et de sérialisation des données échangées par l’API.
- **`services.py`** : contient la logique métier et les traitements de l’application.

# 8. Qu'est-ce qu'un test unitaire ? Qu'est-ce qu'une régression ?

- **Test unitaire** : test qui vérifie le bon fonctionnement d’une petite unité de code (fonction, méthode, classe).
- **Régression** : apparition d’un bug dans une fonctionnalité qui fonctionnait correctement auparavant, souvent après une modification du code.