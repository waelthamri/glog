"""Les classes du modèle du domaine (docs/modeles/domaine.drawio.png).
Elles servent aussi de schémas au contrat d'API (docs/api/openapi.yaml)."""
import datetime
from typing import Literal

from pydantic import BaseModel, Field

HEURE = r"^([01][0-9]|2[0-3]):[0-5][0-9]$"  # une heure écrite « 10:00 »


class Salle(BaseModel):
    nom: str
    capacite: int
    equipements: list[str] = []
    indisponible: bool = Field(default=False, exclude=True)  # absent des réponses, comme dans le contrat


class Reservation(BaseModel):
    salle: str
    enseignant: str
    date: datetime.date
    debut: str
    fin: str
    statut: Literal["confirmée", "annulée"] = "confirmée"


class DemandeReservation(BaseModel):
    """Ce que l'enseignant envoie avec POST /reservations."""
    salle: str
    date: datetime.date
    debut: str = Field(pattern=HEURE)
    fin: str = Field(pattern=HEURE)

    model_config = {"json_schema_extra": {"examples": [
        {"salle": "B14", "date": "2026-11-16", "debut": "10:00", "fin": "12:00"}]}}


class Erreur(BaseModel):
    message: str
