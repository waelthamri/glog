"""US-02 — Réserver une salle : un test par exemple de la story
(docs/stories/US-02-reserver-une-salle.md, tableau des exemples)."""
import datetime

import pytest

from app.modeles import DemandeReservation
from app.service import Conflit, RegleNonRespectee

JOURS = {
    "lundi": datetime.date(2026, 11, 16),
    "mardi": datetime.date(2026, 11, 17),
    "samedi": datetime.date(2026, 11, 21),
    "dimanche": datetime.date(2026, 11, 22),
}

EXEMPLES = [
    # n°  salle  jour        début    fin      décision   code HTTP
    (9,  "B14", "dimanche", "10:00", "12:00", "RM-01",    400),
]

par_exemple = pytest.mark.parametrize(
    "n, salle, jour, debut, fin, attendu, code", EXEMPLES,
    ids=[f"exemple {e[0]}" for e in EXEMPLES])


def decision(service, salle, jour, debut, fin):
    """« acceptée », ou le message de refus (qui cite la règle)."""
    demande = DemandeReservation(salle=salle, date=JOURS[jour], debut=debut, fin=fin)
    try:
        service.reserver(demande, "Mme Ben Ali")
        return "acceptée"
    except (RegleNonRespectee, Conflit) as refus:
        return str(refus)


@par_exemple
def test_regle(service, n, salle, jour, debut, fin, attendu, code):
    """Le Service, sans HTTP : la bonne décision, pour la bonne règle."""
    assert attendu in decision(service, salle, jour, debut, fin)


@par_exemple
def test_contrat(client, n, salle, jour, debut, fin, attendu, code):
    """L'API : même demande, même code HTTP que dans la story."""
    reponse = client.post("/reservations", json={
        "salle": salle, "date": JOURS[jour].isoformat(), "debut": debut, "fin": fin})
    assert reponse.status_code == code
