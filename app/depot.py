from datetime import date
from typing import Dict, List, Optional
from app.modele import Eleve, Moniteur, Voiture, Entretien, Lecon


class Depot:
    def __init__(self) -> None:
        self.eleves: Dict[str, Eleve] = {}
        self.moniteurs: Dict[str, Moniteur] = {}
        self.voitures: List[Voiture] = []
        self.entretiens: List[Entretien] = []
        self.lecons: List[Lecon] = []
        self._compteur_lecons: int = 1000

    def lire_eleve(self, eleve_id: str) -> Optional[Eleve]:
        return self.eleves.get(eleve_id)

    def lire_moniteur(self, moniteur_id: str) -> Optional[Moniteur]:
        return self.moniteurs.get(moniteur_id)

    def lister_lecons_date(self, jour: date) -> List[Lecon]:
        return [
            lecon for lecon in self.lecons
            if lecon.date == jour and lecon.statut != "annulee"
        ]

    def lister_voitures(self) -> List[Voiture]:
        return list(self.voitures)

    def lister_entretiens(self) -> List[Entretien]:
        return list(self.entretiens)

    def enregistrer_lecon(
        self,
        eleve_id: str,
        moniteur_id: str,
        voiture_id: str,
        jour: date,
        heure: str,
    ) -> Lecon:
        self._compteur_lecons += 1
        lecon = Lecon(
            id=f"L-{self._compteur_lecons}",
            eleve_id=eleve_id,
            moniteur_id=moniteur_id,
            voiture_id=voiture_id,
            date=jour,
            heure=heure,
            statut="reservee",
            absent=False,
        )
        self.lecons.append(lecon)
        return lecon
