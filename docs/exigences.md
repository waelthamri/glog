# Exigences — version 2

## Exigences fonctionnelles
- **REQ-F-01** — Le système doit permettre à un enseignant de consulter les salles disponibles. *(inchangée)*
- **REQ-F-02** — Le système doit permettre à un enseignant d'effectuer une réservation d'une salle disponible. *(inchangée)*
- **REQ-F-03** — Le système doit permettre à l'administration de consulter les réservations. *(inchangée)*
- **REQ-F-04a** — Le système doit permettre à l'administration d'ajouter une salle. *(modifiée — R6)*
- **REQ-F-04b** — Le système doit permettre à l'administration de modifier le nom, la capacité et les équipements d'une salle. *(modifiée — R6)*
- **REQ-F-04c** — Le système doit permettre à l'administration de rendre une salle temporairement indisponible. *(modifiée — R6)*
- **REQ-F-05** — Le système doit refuser une réservation qui chevauche, même partiellement, une réservation existante de la même salle. *(modifiée — R4)*
- **REQ-F-06** — Le système doit permettre à un enseignant d'annuler ses propres réservations. *(nouvelle — R3)*

## Règles métier
- **RM-01** — Une réservation n'est possible que du lundi au samedi. *(nouvelle — R5)*
- **RM-02** — Une réservation doit commencer et se terminer entre 8h00 et 18h00. *(nouvelle — R5)*
- **RM-03** — Une réservation dure au maximum 4 heures. *(nouvelle — R5)*
- **RM-04** — Une réservation peut être annulée jusqu'au début de son créneau. *(nouvelle — R3)*
- **RM-05** — Une réservation est confirmée immédiatement, sans validation. *(nouvelle — R2)*

## Exigences non fonctionnelles
- **REQ-NF-01** — Le système doit être simple à utiliser. *(inchangée)*
- **REQ-NF-02** — Le système doit être accessible depuis un ordinateur et un téléphone. *(inchangée)*

## Hors périmètre v1
- Réservation par les étudiants et les clubs — R1
- Validation des réservations par l'administration — R2
- Modification d'une réservation — R3
- Suppression d'une salle — R6
- Réservations répétées — R7 (gardée au backlog en Won't)

## Questions ouvertes
- Notifications par e-mail — R8 (le client n'a pas décidé)
- Une réservation peut-elle commencer à l'heure exacte où la précédente se termine ? — US-02, ligne 5
