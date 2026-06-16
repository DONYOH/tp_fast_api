# Module Bancaire - Gestion des Comptes (Partie 02)

Ce module implémente la logique métier d'un système bancaire d'origine, axé sur la programmation orientée objet (POO), la robustesse de la gestion des données et la levée d'exceptions personnalisées.

## Architecture du Module

Le code est structuré de façon modulaire afin de séparer la définition des structures, les règles métiers et la suite de tests :
* `src/compte.py` : Contient la classe principale `CompteBancaire` et encapsule le solde (`_solde`).
* `src/exceptions.py` : Regroupe les exceptions sur-mesure (`MontantInvalideError` et `SoldeInsuffisantError`).
* `tests/test_compte.py` : Suite de tests unitaires automatisés avec Pytest.

---

## Exécution des Tests

Pour exécuter les tests unitaires associés à ce module, assurez-vous que votre environnement virtuel (`.venv`) est actif, positionnez-vous dans ce répertoire et lancez la commande suivante :

```bash
python -m pytest -v