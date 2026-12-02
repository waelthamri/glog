"""Couche Service : applique les règles métier (ADR-001).
Les heures sont écrites « HH:MM », par exemple « 09:00 » ou « 14:30 »."""
from app.modeles import Reservation


class RegleNonRespectee(Exception):
    """La demande elle-même est fausse : code 400."""


class Conflit(Exception):
    """La demande est correcte, mais l'état actuel l'empêche : code 409."""


def minutes(heure):
    """« 10:30 » devient 630 (minutes depuis minuit)."""
    h, m = heure.split(":")
    return int(h) * 60 + int(m)


def chevauche(debut, fin, reservation):
    """Vrai si le créneau debut–fin chevauche la réservation existante (REQ-F-05)."""
    return (reservation.debut <= debut <= reservation.fin
            or reservation.debut <= fin <= reservation.fin)


class ServiceReservation:
    def __init__(self, depot):
        self.depot = depot

    def chercher_salles_libres(self, date, debut, fin):
        """US-01 — plan : docs/modeles/sequence-voir-salles-libres.drawio.png"""
        if minutes(fin) <= minutes(debut):
            raise RegleNonRespectee("L'heure de fin doit être après l'heure de début.")
        libres = []
        for salle in self.depot.lire_salles():
            reservations = self.depot.lire_reservations(salle.nom, date)
            if not salle.indisponible and not any(chevauche(debut, fin, r) for r in reservations):
                libres.append(salle)
        return libres

    def reserver(self, demande, enseignant):
        """US-02 — plan : docs/modeles/sequence-reserver.drawio.png"""
        # 1. Jour, horaires, durée ?
        if minutes(demande.fin) <= minutes(demande.debut):
            raise RegleNonRespectee("L'heure de fin doit être après l'heure de début.")
        if demande.date.weekday() == 6:  # 0 = lundi … 6 = dimanche
            raise RegleNonRespectee("Une réservation n'est possible que du lundi au samedi (RM-01).")
        # À FAIRE : RM-02 et RM-03

        # 2. Lire la salle. Indisponible ?
        salle = self.depot.lire_salle(demande.salle)
        if salle is None:
            raise RegleNonRespectee(f"La salle {demande.salle} n'existe pas.")
        # À FAIRE : R6

        # 3. Lire les réservations de la salle ce jour. Chevauchement ?
        for reservation in self.depot.lire_reservations(demande.salle, demande.date):
            if chevauche(demande.debut, demande.fin, reservation):
                raise Conflit(f"La salle {demande.salle} est déjà occupée sur ce créneau (REQ-F-05).")

        # 4. Enregistrer la réservation, confirmée tout de suite (RM-05).
        return self.depot.enregistrer(Reservation(
            salle=demande.salle, enseignant=enseignant, date=demande.date,
            debut=demande.debut, fin=demande.fin, statut="confirmée"))
