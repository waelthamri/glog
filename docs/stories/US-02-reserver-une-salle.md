# US-02 — Réserver une salle

En tant qu'enseignant, je veux réserver une salle libre
afin d'y assurer mon cours.

**Exigences liées :** REQ-F-02, REQ-F-05, RM-01, RM-02, RM-03, RM-05, R6

## Exemples

Situation : B12 réservée le lundi 10h00–12h00 · B16 indisponible · B14 libre

| #  | Demande                   | Décision    | Règle                    | Code HTTP |
|----|---------------------------|-------------|--------------------------|-----------|
| 1  | B12, lundi 10h00–12h00    | Refusée     | REQ-F-05 : même créneau  | 409 |
| 2  | B12, lundi 11h00–13h00    | Refusée     | REQ-F-05 : chevauchement | 409 |
| 3  | B12, lundi 09h00–13h00    | Refusée     | REQ-F-05 : englobe       | 409 |
| 4  | B14, lundi 10h00–12h00    | Acceptée    | —                        | 201 |
| 5  | B12, lundi 12h00–14h00    | À confirmer | Question ouverte         | 201 si l'hypothèse est retenue |
| 6  | B14, samedi 14h00–18h00   | Acceptée    | RM-01 à RM-03 : limites  | 201 |
| 7  | B14, lundi 16h00–19h00    | Refusée     | RM-02 : après 18h00      | 400 |
| 8  | B14, mardi 08h00–13h00    | Refusée     | RM-03 : 5 heures         | 400 |
| 9  | B14, dimanche 10h00–12h00 | Refusée     | RM-01 : dimanche         | 400 |
| 10 | B16, lundi 14h00–16h00    | Refusée     | R6 : indisponible        | 409 |

## Critères d'acceptation
- [ ] Étant donné que B14 est libre le lundi de 10h00 à 12h00, quand je la
  réserve pour ce créneau, alors la réservation est confirmée et B14
  n'apparaît plus dans les salles libres de ce créneau.
- [ ] Étant donné que B12 est réservée le lundi de 10h00 à 12h00, quand je
  demande B12 le lundi de 11h00 à 13h00, alors la réservation est refusée
  et un message indique que la salle est déjà occupée sur ce créneau.
- [ ] Étant donné que B14 est libre le mardi, quand je demande B14 le mardi
  de 08h00 à 13h00, alors la réservation est refusée et un message indique
  qu'une réservation ne peut pas dépasser 4 heures.

## Questions ouvertes
- Ligne 5 : une réservation peut-elle commencer à l'heure exacte où la
  précédente se termine ? Hypothèse en attendant la réponse du client :
  oui (la salle est libre à 12h00).
