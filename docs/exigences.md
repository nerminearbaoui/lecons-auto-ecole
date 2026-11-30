
# Exigences du projet — Auto-école

## 1. Présentation du projet

Le projet consiste à développer un site web permettant de faciliter la planification et la réservation des leçons de conduite au sein d'une auto-école.

Le système doit coordonner les élèves, les moniteurs, les véhicules, la secrétaire et la gérante, tout en prenant en compte les disponibilités et les contraintes de l'auto-école.

## 2. Parties prenantes

| Acteur | Rôle |
|---|---|
| Élève | Réserver directement une leçon avec un moniteur. |
| Moniteur (4) | Consulter son planning et signaler les élèves absents. |
| Secrétaire | Gérer les demandes de réservation reçues par téléphone. |
| Gérante | Gérer les véhicules et suivre les heures de conduite des élèves. |

## 3. Exigences fonctionnelles

| ID | Exigence | Acteur concerné |
|---|---|---|
| REQ-F-01 | Le système doit permettre à un élève de réserver une leçon avec un moniteur sans passer par le bureau. | Élève |
| REQ-F-02 | Le système doit permettre à la secrétaire de gérer les réservations demandées par téléphone. | Secrétaire |
| REQ-F-03 | Le système doit permettre aux moniteurs de consulter leur planning. | Moniteur |
| REQ-F-04 | Le système doit permettre aux moniteurs de signaler les élèves absents. | Moniteur |
| REQ-F-05 | Le système doit permettre à la gérante de suivre les heures de conduite de chaque élève. | Gérante |
| REQ-F-06 | Le système doit permettre à la gérante de gérer les véhicules. | Gérante |
| REQ-F-07 | Le système doit prendre en compte les élèves proches de l'examen afin de leur permettre de s'entraîner davantage. | Gérante / Moniteur |

**Remarque :** REQ-F-06 et REQ-F-07 nécessitent des précisions du client concernant les opérations de gestion des véhicules et les critères de priorité des élèves.

## 4. Exigences non fonctionnelles

| ID | Exigence | Description |
|---|---|---|
| REQ-NF-01 | Fiabilité | Le site doit être fiable. |
| REQ-NF-02 | Facilité d'utilisation | Le site doit être simple à utiliser. |

Ces exigences devront être précisées avec des critères mesurables.

## 5. Règles métier et contraintes

| ID | Règle / contrainte | Description |
|---|---|---|
| REG-01 | Disponibilité des moniteurs | Une réservation doit tenir compte de la disponibilité du moniteur. |
| REG-02 | Disponibilité des véhicules | La disponibilité des voitures doit être prise en compte. |
| REG-03 | Limite quotidienne | Un élève ne doit pas prendre trop de leçons dans une journée. |
| REG-04 | Charge de travail | Un moniteur ne doit pas être surchargé. |
| REG-05 | Pause des moniteurs | Les moniteurs doivent bénéficier d'une pause à midi. |
| REG-06 | Organisation du planning | Les leçons doivent s'enchaîner sans périodes inutilisées. |
| REG-07 | Absences | Les absences sans préavis doivent être traitées selon des modalités à définir. |

## 6. Ressources du projet

- 4 moniteurs.
- 3 voitures.
- Une secrétaire.
- Une gérante.
- Les élèves de l'auto-école.

## 7. Points à clarifier avec le client

- Quelle est la durée normale d'une leçon ?
- Combien de leçons un élève peut-il réserver par jour ?
- Quelle est la charge maximale d'un moniteur ?
- Quelle est la durée de la pause de midi ?
- Comment les trois voitures sont-elles réparties entre les quatre moniteurs ?
- Quelles opérations la gérante doit-elle effectuer pour gérer les véhicules ?
- Comment identifier les élèves proches de l'examen ?
- Quelles sanctions appliquer en cas d'absence injustifiée ?
- Un élève peut-il annuler ou modifier une réservation ?
- Comment mesurer la fiabilité et la simplicité du site ?

## 8. Fonctionnalités hors périmètre initial

Le paiement en ligne n'est pas inclus dans le périmètre initial, car il n'est pas mentionné dans la demande du client. Son intégration nécessiterait une validation.

## 9. Traçabilité

Les exigences sont issues de l'analyse des besoins réalisée dans le TP1.

Chaque exigence devra être précisée, vérifiée et mise à jour au fur et à mesure de l'avancement du projet et des réponses du client.
