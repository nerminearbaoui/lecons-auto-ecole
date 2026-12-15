from datetime import date
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from app.depot import Depot
from app.modele import Conflit, DemandeLecon, RegleNonRespectee
from app.service import ServiceReservation


class DemandeLeconSchema(BaseModel):
    eleveId: str
    moniteurId: str
    date: date
    heure: str


class LeconSchema(BaseModel):
    id: str
    eleveId: str
    moniteurId: str
    voitureId: str
    date: str
    heure: str
    statut: str
    absent: bool


def creer_application(
    depot: Depot | None = None,
    service: ServiceReservation | None = None,
) -> FastAPI:
    app = FastAPI(title="Auto-école — Planification des leçons de conduite")
    depot_courant = depot or Depot()
    service_courant = service or ServiceReservation(depot_courant)

    @app.exception_handler(RegleNonRespectee)
    async def gerer_regle_non_respectee(_: Request, exc: RegleNonRespectee):
        return JSONResponse(status_code=400, content={"message": str(exc)})

    @app.exception_handler(Conflit)
    async def gerer_conflit(_: Request, exc: Conflit):
        return JSONResponse(status_code=409, content={"message": str(exc)})

    @app.post("/lecons", response_model=LeconSchema, status_code=201)
    def post_lecon(corps: DemandeLeconSchema):
        demande = DemandeLecon(
            eleve_id=corps.eleveId,
            moniteur_id=corps.moniteurId,
            date=corps.date,
            heure=corps.heure,
        )
        lecon = service_courant.reserver_lecon(demande)
        return LeconSchema(
            id=lecon.id,
            eleveId=lecon.eleve_id,
            moniteurId=lecon.moniteur_id,
            voitureId=lecon.voiture_id,
            date=lecon.date.isoformat(),
            heure=lecon.heure,
            statut=lecon.statut,
            absent=lecon.absent,
        )

    return app


app = creer_application()
