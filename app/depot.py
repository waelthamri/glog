"""Couche Dépôt : lit et enregistre les données dans la base (ADR-001)."""
import json
import sqlite3

from app.modeles import Reservation, Salle


class Depot:
    def __init__(self, fichier=":memory:"):
        self.base = sqlite3.connect(fichier, check_same_thread=False)
        self.base.row_factory = sqlite3.Row
        self.base.executescript("""
            CREATE TABLE IF NOT EXISTS salle (
                nom TEXT PRIMARY KEY, capacite INTEGER, equipements TEXT, indisponible INTEGER);
            CREATE TABLE IF NOT EXISTS reservation (
                id INTEGER PRIMARY KEY, salle TEXT REFERENCES salle(nom), enseignant TEXT,
                date TEXT, debut TEXT, fin TEXT, statut TEXT);
        """)

    def ajouter_salle(self, salle):
        self.base.execute("INSERT INTO salle VALUES (?, ?, ?, ?)",
                          (salle.nom, salle.capacite, json.dumps(salle.equipements), salle.indisponible))
        self.base.commit()

    def lire_salles(self):
        lignes = self.base.execute("SELECT * FROM salle ORDER BY nom").fetchall()
        return [self._salle(ligne) for ligne in lignes]

    def lire_salle(self, nom):
        """La salle qui porte ce nom, ou None si elle n'existe pas."""
        ligne = self.base.execute("SELECT * FROM salle WHERE nom = ?", (nom,)).fetchone()
        return self._salle(ligne) if ligne else None

    def lire_reservations(self, nom_salle, date):
        """Les réservations confirmées d'une salle, un jour donné."""
        lignes = self.base.execute(
            "SELECT * FROM reservation WHERE salle = ? AND date = ? AND statut = 'confirmée'",
            (nom_salle, date.isoformat())).fetchall()
        return [Reservation(salle=l["salle"], enseignant=l["enseignant"], date=l["date"],
                            debut=l["debut"], fin=l["fin"], statut=l["statut"]) for l in lignes]

    def enregistrer(self, reservation):
        self.base.execute(
            "INSERT INTO reservation (salle, enseignant, date, debut, fin, statut) VALUES (?, ?, ?, ?, ?, ?)",
            (reservation.salle, reservation.enseignant, reservation.date.isoformat(),
             reservation.debut, reservation.fin, reservation.statut))
        self.base.commit()
        return reservation

    def _salle(self, ligne):
        return Salle(nom=ligne["nom"], capacite=ligne["capacite"],
                     equipements=json.loads(ligne["equipements"]), indisponible=bool(ligne["indisponible"]))
