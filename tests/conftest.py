from datetime import date
import pytest
from fastapi.testclient import TestClient
from app.depot import Depot
from app.main import creer_application
from app.modele import Eleve, Entretien, Moniteur, Voiture
from app.service import ServiceReservation

DATE_AUJOURDHUI = date(2026, 3, 2)


@pytest.fixture
def depot() -> Depot:
    d = Depot()

    for mid in ["M1", "M2", "M3", "M4"]:
        d.moniteurs[mid] = Moniteur(id=mid, nom=f"Moniteur {mid}")

    for vid in ["V1", "V2", "V3"]:
        d.voitures.append(Voiture(id=vid))

    d.eleves["Sami"] = Eleve(id="Sami", nom="Sami")
    d.eleves["Lina"] = Eleve(id="Lina", nom="Lina")
    d.eleves["Yanis"] = Eleve(
        id="Yanis", nom="Yanis", date_examen=date(2026, 3, 21)
    )
    d.eleves["Hugo"] = Eleve(
        id="Hugo", nom="Hugo", date_derniere_absence=date(2026, 2, 17)
    )
    d.eleves["Ines"] = Eleve(
        id="Ines", nom="Ines", date_derniere_absence=date(2026, 2, 16)
    )
    d.eleves["Autre"] = Eleve(id="Autre", nom="Autre")

    d.enregistrer_lecon("Autre", "M1", "V1", date(2026, 3, 3), "10:00")
    d.enregistrer_lecon("Autre", "M2", "V2", date(2026, 3, 3), "10:00")
    d.enregistrer_lecon("Autre", "M3", "V3", date(2026, 3, 3), "10:00")

    d.enregistrer_lecon("Autre", "M2", "V1", date(2026, 3, 4), "12:00")

    for h in ["08:00", "09:00", "10:00", "11:00", "12:00", "14:00", "15:00"]:
        d.enregistrer_lecon("Autre", "M3", "V1", date(2026, 3, 5), h)

    d.enregistrer_lecon("Lina", "M1", "V1", date(2026, 3, 6), "08:00")
    d.enregistrer_lecon("Lina", "M1", "V1", date(2026, 3, 6), "09:00")

    for jour in [date(2026, 3, 13), date(2026, 3, 14)]:
        d.enregistrer_lecon("Yanis", "M1", "V1", jour, "08:00")
        d.enregistrer_lecon("Yanis", "M1", "V1", jour, "09:00")

    for jour in [date(2026, 3, 9), date(2026, 3, 11)]:
        d.enregistrer_lecon("Autre", "M1", "V1", jour, "09:00")
        d.enregistrer_lecon("Autre", "M2", "V2", jour, "09:00")

    d.entretiens.append(
        Entretien(
            voiture_id="V3",
            debut=date(2026, 3, 9),
            fin=date(2026, 3, 10),
        )
    )

    return d


@pytest.fixture
def service(depot: Depot) -> ServiceReservation:
    return ServiceReservation(depot, fournisseur_date=lambda: DATE_AUJOURDHUI)


@pytest.fixture
def client(depot: Depot, service: ServiceReservation) -> TestClient:
    app = creer_application(depot=depot, service=service)
    return TestClient(app)
