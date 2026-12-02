"""Les données de départ de chaque test. pytest les recrée avant chaque test."""
import datetime

import pytest
from fastapi.testclient import TestClient

from app.depot import Depot
from app.main import creer_app
from app.modeles import Reservation, Salle
from app.service import ServiceReservation


@pytest.fixture
def depot():
    """Étant donné : B12 réservée le lundi 10h00–12h00 · B16 indisponible · B14 libre
    (la situation des exemples de US-02)."""
    depot = Depot()
    depot.ajouter_salle(Salle(nom="B12", capacite=40, equipements=["vidéoprojecteur"]))
    depot.ajouter_salle(Salle(nom="B14", capacite=30))
    depot.ajouter_salle(Salle(nom="B16", capacite=60, indisponible=True))
    depot.enregistrer(Reservation(salle="B12", enseignant="M. Trabelsi",
                                  date=datetime.date(2026, 11, 16), debut="10:00", fin="12:00"))
    return depot


@pytest.fixture
def service(depot):
    """Le Service seul, sans HTTP."""
    return ServiceReservation(depot)


@pytest.fixture
def client(depot):
    """Un client qui envoie de vraies requêtes HTTP à l'API."""
    return TestClient(creer_app(depot))
