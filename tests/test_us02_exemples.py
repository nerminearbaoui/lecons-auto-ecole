from datetime import date
import pytest
from app.modele import Conflit, DemandeLecon, RegleNonRespectee

EXEMPLES = [
    (1, "Sami", "M4", "2026-03-04", "14:00", "acceptee", 201),
    (2, "Sami", "M1", "2026-03-03", "10:00", "RM-07", 409),
    (3, "Sami", "M4", "2026-03-03", "10:00", "RM-07", 409),
    (4, "Sami", "M2", "2026-03-04", "13:00", "RM-06", 409),
    (5, "Sami", "M3", "2026-03-05", "16:00", "RM-05", 409),
    (6, "Lina", "M4", "2026-03-06", "16:00", "RM-04", 409),
    (7, "Yanis", "M4", "2026-03-14", "10:00", "acceptee", 201),
    (8, "Yanis", "M4", "2026-03-13", "10:00", "RM-04", 409),
    (9, "Sami", "M4", "2026-03-08", "10:00", "RM-01", 400),
    (10, "Sami", "M4", "2026-03-09", "07:00", "RM-02", 400),
    (11, "Sami", "M4", "2026-03-09", "19:00", "RM-02", 400),
    (12, "Sami", "M4", "2026-03-04", "18:00", "acceptee", 201),
    (13, "Sami", "M4", "2026-03-04", "10:30", "RM-02", 400),
    (14, "Sami", "M4", "2026-03-16", "10:00", "acceptee", 201),
    (15, "Sami", "M4", "2026-03-17", "10:00", "RM-03", 409),
    (16, "Hugo", "M4", "2026-03-04", "15:00", "RM-09", 409),
    (17, "Ines", "M4", "2026-03-04", "15:00", "acceptee", 201),
    (18, "Sami", "M4", "2026-03-09", "09:00", "RM-08", 409),
    (19, "Sami", "M4", "2026-03-11", "09:00", "acceptee", 201),
]


@pytest.mark.parametrize(
    "num,eleve,moniteur,date_iso,heure,attendu,code_http",
    EXEMPLES,
    ids=[f"exemple {e[0]}" for e in EXEMPLES],
)
def test_regle(service, num, eleve, moniteur, date_iso, heure, attendu, code_http):
    demande = DemandeLecon(
        eleve_id=eleve,
        moniteur_id=moniteur,
        date=date.fromisoformat(date_iso),
        heure=heure,
    )
    if attendu == "acceptee":
        lecon = service.reserver_lecon(demande)
        assert lecon.statut == "reservee"
        assert lecon.voiture_id in {"V1", "V2", "V3"}
    else:
        with pytest.raises((RegleNonRespectee, Conflit)) as exc_info:
            service.reserver_lecon(demande)
        assert attendu in str(exc_info.value)


@pytest.mark.parametrize(
    "num,eleve,moniteur,date_iso,heure,attendu,code_http",
    EXEMPLES,
    ids=[f"exemple {e[0]}" for e in EXEMPLES],
)
def test_contrat(client, num, eleve, moniteur, date_iso, heure, attendu, code_http):
    reponse = client.post(
        "/lecons",
        json={
            "eleveId": eleve,
            "moniteurId": moniteur,
            "date": date_iso,
            "heure": heure,
        },
    )
    assert reponse.status_code == code_http
    donnees = reponse.json()
    if attendu == "acceptee":
        assert donnees["statut"] == "reservee"
        assert donnees["voitureId"] in {"V1", "V2", "V3"}
    else:
        assert attendu in donnees["message"]
