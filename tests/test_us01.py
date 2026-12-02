"""US-01 — Voir les salles libres : le test de son critère d'acceptation."""


def test_b12_reservee_n_apparait_pas(client):
    # Étant donné : B12 réservée le lundi 16 novembre de 10h00 à 12h00 (conftest.py)
    # Quand : je cherche les salles libres ce lundi de 10h00 à 12h00
    reponse = client.get("/salles/libres",
                         params={"date": "2026-11-16", "debut": "10:00", "fin": "12:00"})
    # Alors : B12 n'apparaît pas dans la liste
    assert reponse.status_code == 200
    noms = [salle["nom"] for salle in reponse.json()]
    assert "B12" not in noms
