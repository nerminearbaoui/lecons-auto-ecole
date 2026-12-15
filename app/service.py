from datetime import date, timedelta
from typing import Callable, Optional
from app.depot import Depot
from app.modele import Conflit, DemandeLecon, Lecon, RegleNonRespectee


def analyser_heure(heure_str: str) -> tuple[int, int]:
    try:
        morceaux = heure_str.split(":")
        if len(morceaux) != 2:
            raise ValueError
        heures = int(morceaux[0])
        minutes = int(morceaux[1])
        if not (0 <= heures <= 23 and 0 <= minutes <= 59):
            raise ValueError
        return heures, minutes
    except ValueError as exc:
        raise RegleNonRespectee("Format d'heure invalide (RM-02).") from exc


class ServiceReservation:
    def __init__(
        self,
        depot: Depot,
        fournisseur_date: Callable[[], date] = date.today,
    ) -> None:
        self.depot = depot
        self.aujourd_hui = fournisseur_date

    def reserver_lecon(self, demande: DemandeLecon) -> Lecon:
        # 1. Jour lundi-samedi, heure pile entre 8h et 18h ? (400)
        if demande.date.weekday() == 6:
            raise RegleNonRespectee(
                "Les leçons ont lieu uniquement du lundi au samedi (RM-01)."
            )

        heures, minutes = analyser_heure(demande.heure)
        if minutes != 0:
            raise RegleNonRespectee(
                "Une leçon doit commencer à l'heure pile (RM-02)."
            )
        if heures < 8 or heures > 18:
            raise RegleNonRespectee(
                "Une leçon doit débuter entre 8h00 et 18h00 (RM-02)."
            )

        aujourd_hui = self.aujourd_hui()
        if demande.date < aujourd_hui:
            raise RegleNonRespectee(
                "Impossible de réserver une leçon à une date passée (RM-02)."
            )

        # 2. Lire élève, moniteur, leçons, voitures, entretiens
        eleve = self.depot.lire_eleve(demande.eleve_id)
        if eleve is None:
            raise RegleNonRespectee(f"L'élève {demande.eleve_id} est inconnu.")

        moniteur = self.depot.lire_moniteur(demande.moniteur_id)
        if moniteur is None:
            raise RegleNonRespectee(f"Le moniteur {demande.moniteur_id} est inconnu.")

        lecons_du_jour = self.depot.lister_lecons_date(demande.date)
        voitures = self.depot.lister_voitures()
        entretiens = self.depot.lister_entretiens()

        # 3. 14 jours, limites, pause, suspension, moniteur libre ? (409)
        ecart_jours = (demande.date - aujourd_hui).days
        if ecart_jours > 14:
            raise Conflit(
                "Réservation impossible plus de 14 jours à l'avance (RM-03)."
            )

        if eleve.date_derniere_absence is not None:
            date_reprise = eleve.date_derniere_absence + timedelta(days=14)
            if aujourd_hui < date_reprise:
                raise Conflit(
                    f"L'élève est suspendu suite à une absence jusqu'au {date_reprise.isoformat()} (RM-09)."
                )

        lecons_eleve = [l for l in lecons_du_jour if l.eleve_id == eleve.id]
        if any(l.heure == demande.heure for l in lecons_eleve):
            raise Conflit("L'élève a déjà une leçon à cette heure (RM-07).")

        limite_eleve = 2
        if eleve.date_examen is not None:
            debut_periode_examen = eleve.date_examen - timedelta(days=7)
            if debut_periode_examen <= demande.date < eleve.date_examen:
                limite_eleve = 3

        if len(lecons_eleve) >= limite_eleve:
            raise Conflit(
                f"Limite quotidienne atteinte : maximum {limite_eleve} leçons par jour pour cet élève (RM-04)."
            )

        lecons_moniteur = [l for l in lecons_du_jour if l.moniteur_id == moniteur.id]
        if any(l.heure == demande.heure for l in lecons_moniteur):
            raise Conflit(
                f"Le moniteur {moniteur.id} a déjà une leçon à {demande.heure} (RM-07)."
            )

        if len(lecons_moniteur) >= 7:
            raise Conflit(
                f"Le moniteur {moniteur.id} a déjà atteint sa limite de 7 leçons par jour (RM-05)."
            )

        heures_moniteur = {l.heure for l in lecons_moniteur}
        if demande.heure == "12:00" and "13:00" in heures_moniteur:
            raise Conflit(
                "Pause de midi obligatoire : le moniteur donne déjà la leçon de 13h00 (RM-06)."
            )
        if demande.heure == "13:00" and "12:00" in heures_moniteur:
            raise Conflit(
                "Pause de midi obligatoire : le moniteur donne déjà la leçon de 12h00 (RM-06)."
            )

        # 4. Chercher une voiture libre (RM-07 voiture et RM-08) (409)
        voitures_occupees_heure = {
            l.voiture_id for l in lecons_du_jour if l.heure == demande.heure
        }
        voitures_en_entretien = {
            e.voiture_id
            for e in entretiens
            if e.debut <= demande.date <= e.fin
        }

        voiture_attribuee: Optional[str] = None
        for voiture in voitures:
            if (
                voiture.id not in voitures_occupees_heure
                and voiture.id not in voitures_en_entretien
            ):
                voiture_attribuee = voiture.id
                break

        if voiture_attribuee is None:
            if voitures_en_entretien:
                raise Conflit(
                    "Aucune voiture libre à ce créneau : véhicule occupé ou en entretien (RM-07 / RM-08)."
                )
            raise Conflit(
                "Aucune voiture libre à ce créneau (RM-07)."
            )

        # 5. Enregistrer la leçon et la confirmer immédiatement (RM-10)
        return self.depot.enregistrer_lecon(
            eleve_id=eleve.id,
            moniteur_id=moniteur.id,
            voiture_id=voiture_attribuee,
            jour=demande.date,
            heure=demande.heure,
        )
