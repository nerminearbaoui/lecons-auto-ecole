# Auto-école — Planification des leçons de conduite

Projet de Génie Logiciel, équipe LIBIS 1 · G2 : Nermine Arbaoui, Maram Aidli, Amal Matmati , mootassam jebarri.

## Le projet

Une auto-école veut que ses élèves réservent eux-mêmes leurs leçons de conduite en ligne. L'application choisit une voiture libre, vérifie toutes les règles de l'auto-école (horaires, limites par jour, pause des moniteurs, entretien des voitures) et sanctionne les absences. La secrétaire, les moniteurs et la gérante ont aussi chacun leurs actions.

Les réponses du client à nos questions sont dans `responses.md`.

## Contenu du dépôt

```
auto-ecole/
├── README.md
├── responses.md                 réponses du client
├── docs/
│   ├── exigences.md             exigences et règles métier (TP2)
│   ├── backlog.md               backlog du produit (TP2)
│   ├── stories/                 une User Story par fichier
│   │   └── US-02-reserver-une-lecon.md
│   ├── modeles/                 diagrammes (TP3)
│   │   ├── cas-utilisation.drawio.png
│   │   ├── domaine.drawio.png
│   │   ├── sequence-reserver.drawio.png
│   │   ├── sequence-voir-creneaux-libres.drawio.png
│   │   └── sequence-marquer-absence.drawio.png
│   └── api/
│       └── openapi.yaml         contrat d'API (TP3)
└── tp/
    └── TP1-reponses.md          réponses du TP1
```

## Où trouver quoi

- **TP1** : le cadrage (problème, parties prenantes, premières exigences) est dans `tp/TP1-reponses.md`.
- **TP2** : les exigences dans `docs/exigences.md`, le backlog dans `docs/backlog.md`, les User Stories dans `docs/stories/`.
- **TP3** : les diagrammes sont dans `docs/modeles/`. Les fichiers `.drawio.png` s'ouvrent dans draw.io pour être modifiés. Le contrat d'API `docs/api/openapi.yaml` s'ouvre dans [Swagger Editor](https://editor.swagger.io).

Les trois stories du TP3 sont : réserver une leçon, voir les créneaux libres et marquer un élève absent.
