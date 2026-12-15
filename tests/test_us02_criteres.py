"""US-02 — Réserver une leçon : tests des 5 critères d'acceptation."""


def test_critere_1_reservation_confirmee_avec_voiture_attribuee(client):
    reponse = client.post(
        "/lecons",
        json={
            "eleveId": "Sami",
            "moniteurId": "M4",
            "date": "2026-03-04",
            "heure": "14:00",
        },
    )
    assert reponse.status_code == 201
    corps = reponse.json()
    assert corps["statut"] == "reservee"
    assert corps["voitureId"] in {"V1", "V2", "V3"}


def test_critere_2_limite_2_lecons_par_jour_hors_examen(client):
    reponse = client.post(
        "/lecons",
        json={
            "eleveId": "Lina",
            "moniteurId": "M4",
            "date": "2026-03-06",
            "heure": "16:00",
        },
    )
    assert reponse.status_code == 409
    assert "2 leçons par jour" in reponse.json()["message"]


def test_critere_3_troisieme_lecon_permise_en_periode_examen(client):
    reponse = client.post(
        "/lecons",
        json={
            "eleveId": "Yanis",
            "moniteurId": "M4",
            "date": "2026-03-14",
            "heure": "10:00",
        },
    )
    assert reponse.status_code == 201
    assert reponse.json()["statut"] == "reservee"


def test_critere_4_refus_lecon_le_dimanche(client):
    reponse = client.post(
        "/lecons",
        json={
            "eleveId": "Sami",
            "moniteurId": "M4",
            "date": "2026-03-08",
            "heure": "10:00",
        },
    )
    assert reponse.status_code == 400
    assert "lundi au samedi" in reponse.json()["message"]


def test_critere_5_refus_aucune_voiture_libre_avec_entretien(client):
    reponse = client.post(
        "/lecons",
        json={
            "eleveId": "Sami",
            "moniteurId": "M4",
            "date": "2026-03-09",
            "heure": "09:00",
        },
    )
    assert reponse.status_code == 409
    assert "Aucune voiture libre" in reponse.json()["message"]
