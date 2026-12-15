from dataclasses import dataclass
from datetime import date
from typing import Optional


class RegleNonRespectee(Exception):
    """Erreur 400 : la demande elle-même enfreint une règle de format, de jour ou d'horaire."""


class Conflit(Exception):
    """Erreur 409 : la demande est valide mais entre en conflit avec l'état du planning."""


@dataclass
class Eleve:
    id: str
    nom: str
    date_examen: Optional[date] = None
    date_derniere_absence: Optional[date] = None


@dataclass
class Moniteur:
    id: str
    nom: str


@dataclass
class Voiture:
    id: str


@dataclass
class Entretien:
    voiture_id: str
    debut: date
    fin: date


@dataclass
class Lecon:
    id: str
    eleve_id: str
    moniteur_id: str
    voiture_id: str
    date: date
    heure: str
    statut: str = "reservee"
    absent: bool = False


@dataclass
class DemandeLecon:
    eleve_id: str
    moniteur_id: str
    date: date
    heure: str
