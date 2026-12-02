"""Couche API : reçoit les requêtes HTTP et renvoie les réponses (ADR-001).
Aucune règle métier ici : elles sont toutes dans le Service."""
import datetime

from fastapi import FastAPI, Query
from fastapi.exceptions import RequestValidationError
from fastapi.openapi.utils import get_openapi
from fastapi.responses import JSONResponse

from app.depot import Depot
from app.modeles import HEURE, DemandeReservation, Erreur, Reservation, Salle
from app.service import Conflit, RegleNonRespectee, ServiceReservation

ENSEIGNANT_CONNECTE = "Mme Ben Ali"  # l'authentification n'est pas traitée dans ce TP


def reponse_refus(description):
    """Une réponse d'erreur du contrat : un objet Erreur, avec sa description."""
    return {"model": Erreur, "description": description}


def creer_app(depot):
    service = ServiceReservation(depot)
    app = FastAPI(title="Réservation de salles", version="1.0.0")

    @app.exception_handler(RequestValidationError)
    def demande_mal_ecrite(requete, erreur):
        return JSONResponse(status_code=400, content={
            "message": "Demande mal écrite : vérifiez la date (AAAA-MM-JJ) et les heures (HH:MM)."})

    @app.get("/salles/libres", summary="Voir les salles libres sur un créneau (US-01)",
             response_model=list[Salle], response_description="Liste des salles libres sur le créneau",
             responses={400: reponse_refus("Paramètres invalides (date ou heure mal écrite, fin avant début)")})
    def voir_salles_libres(date: datetime.date, debut: str = Query(pattern=HEURE),
                           fin: str = Query(pattern=HEURE)):
        try:
            return service.chercher_salles_libres(date, debut, fin)
        except RegleNonRespectee as refus:
            return JSONResponse(status_code=400, content={"message": str(refus)})

    @app.post("/reservations", summary="Réserver une salle (US-02)", status_code=201,
              response_model=Reservation, response_description="Réservation créée",
              responses={400: reponse_refus("Demande refusée par une règle (jour, horaires, durée)"),
                         409: reponse_refus("Conflit avec l'état actuel (salle déjà réservée ou indisponible)")})
    def reserver(demande: DemandeReservation):
        try:
            return service.reserver(demande, ENSEIGNANT_CONNECTE)
        except RegleNonRespectee as refus:
            return JSONResponse(status_code=400, content={"message": str(refus)})
        except Conflit as refus:
            return JSONResponse(status_code=409, content={"message": str(refus)})

    app.openapi = lambda: contrat(app)
    return app


def contrat(app):
    """Le contrat affiché sur /docs. FastAPI y ajoute une réponse 422 que notre
    contrat n'a pas (une demande mal écrite reçoit 400) : on la retire."""
    if app.openapi_schema is None:
        schema = get_openapi(title=app.title, version=app.version, routes=app.routes)
        for operations in schema["paths"].values():
            for operation in operations.values():
                operation["responses"].pop("422", None)
        for nom in ("HTTPValidationError", "ValidationError"):
            schema["components"]["schemas"].pop(nom, None)
        app.openapi_schema = schema
    return app.openapi_schema


def depot_de_demonstration():
    """La situation des exemples de US-02 : B12 réservée le lundi 16 novembre 2026
    de 10h00 à 12h00, B16 indisponible, B14 libre. Elle revient à chaque redémarrage."""
    depot = Depot()
    depot.ajouter_salle(Salle(nom="B12", capacite=40, equipements=["vidéoprojecteur"]))
    depot.ajouter_salle(Salle(nom="B14", capacite=30))
    depot.ajouter_salle(Salle(nom="B16", capacite=60, indisponible=True))
    depot.enregistrer(Reservation(salle="B12", enseignant="M. Trabelsi",
                                  date=datetime.date(2026, 11, 16), debut="10:00", fin="12:00"))
    return depot


# L'application lancée par : uvicorn app.main:app --reload
app = creer_app(depot_de_demonstration())
