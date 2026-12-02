# reservation-salles

Projet fil rouge du module Génie logiciel : une application universitaire de réservation de salles.

Dépôt de départ du TP4.

## Structure du dépôt

```
reservation-salles/
├── docs/                    ← la documentation des TP1 à TP3 (exigences, stories, modèles, contrat d'API)
├── app/                     ← le code, en couches (ADR-001)
│   ├── main.py              ← API : les routes GET /salles/libres et POST /reservations
│   ├── service.py           ← Service : les règles métier
│   ├── depot.py             ← Dépôt : lit et enregistre dans la base
│   └── modeles.py           ← les classes du modèle du domaine
├── tests/                   ← les tests automatisés (pytest)
├── .github/
│   ├── workflows/tests.yml  ← l'intégration continue : GitHub lance les tests à chaque envoi
│   └── pull_request_template.md ← le modèle de pull request (Definition of Done)
└── tp/
    └── TP4-reponses.md      ← vos réponses écrites
```

## Travailler dans un Codespace

1. Sur la page du dépôt : **Code** → onglet **Codespaces** → **Create codespace on main**.
2. Dans le terminal, `pytest` lance tous les tests.
3. Pour essayer l'application : `uvicorn app.main:app --reload`, puis ouvrez le port 8000 et ajoutez `/docs` à la fin de l'adresse.

## Les tests sur GitHub

À chaque `git push`, GitHub lance tous les tests (fichier `.github/workflows/tests.yml`). Le résultat s'affiche dans l'onglet **Actions** et sur la pull request : une coche verte si tous les tests passent, une croix rouge sinon.

## Avancement

| Story | État |
|-------|------|
| US-01 Voir les salles libres | Codée et testée |
| US-02 Réserver une salle | Commencée : RM-01 et le chevauchement |
