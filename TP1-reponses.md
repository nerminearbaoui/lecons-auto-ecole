# TP1 — Sujet 2 : Auto-école, planification des leçons de conduite

Équipe LIBIS 1 · G2 : Nermine Arbaoui, Maram Aidli, Amal Matmati

## Introduction

L'auto-école veut mieux organiser ses leçons de conduite et laisser les élèves les réserver eux-mêmes. Le système concerne les élèves, les 4 moniteurs, les 3 voitures, la secrétaire et la gérante. Il doit tenir compte des disponibilités, des absences, des pauses, de la charge des moniteurs, du suivi des heures et des élèves proches de l'examen.

## Partie 1 — Problème, parties prenantes et objectifs

### Q1 — Le problème métier

L'auto-école a du mal à organiser ses leçons : il faut faire coïncider les demandes des élèves, la disponibilité des moniteurs et des voitures, les absences, les horaires et le suivi des heures de conduite.

« Mettre en place un site web pour gérer les leçons » est une solution, pas le problème. Le vrai problème, c'est l'organisation des réservations et des ressources.

### Q2 — Les parties prenantes

| Partie prenante | Statut | Rôle / intérêt |
|---|---|---|
| Élèves | Citée dans la demande | Réserver une leçon avec un moniteur sans passer par le bureau |
| Moniteurs (4) | Citée | Consulter leur planning, signaler les élèves absents, ne pas être surchargés, avoir une pause à midi |
| Secrétaire | Citée | Gérer les leçons des élèves qui appellent |
| Gérante | Citée | Gérer les véhicules et suivre les heures de chaque élève |
| Responsable du site (maintenance) | Possible | Le client n'en parle pas |
| Personne qui entretient les voitures | Possible | Le client n'en parle pas |

Les deux dernières ne sont pas des acteurs confirmés. On ne les compte pas tant que le client ne les a pas citées.

### Q3 — Deux objectifs SMART

| ID | Objectif |
|---|---|
| OBJ-01 | Réduire les conflits de réservation (moniteur ou voiture indisponible) de [valeur actuelle] à [valeur cible] en [durée à convenir]. |
| OBJ-02 | Réduire le temps total sans leçon dans les plannings de [valeur actuelle] à [valeur cible] dans les [délai à convenir] après la mise en service. |

Le client n'a donné aucun chiffre. On les demandera au lieu de les inventer.

### Q4 — L'objectif le plus difficile à mesurer

C'est « les leçons s'enchaînent sans trou dans le planning ». Le client ne dit pas ce qu'est un trou : quelques minutes, une demi-heure, plus ? On pourrait mesurer le temps total sans leçon, le nombre de créneaux vides ou le temps moyen entre deux leçons. Le client doit choisir l'indicateur et la valeur cible.

## Partie 2 — Ce que l'on sait et ce que l'on ne sait pas

### Q5 — Classement des informations

| Élément | Catégorie | Pourquoi |
|---|---|---|
| Les élèves réservent une leçon avec un moniteur | Dans le périmètre | Demandé directement |
| La secrétaire gère les leçons demandées par téléphone | Dans le périmètre | Tâche donnée à la secrétaire |
| Les moniteurs consultent leur planning | Dans le périmètre | Demandé |
| Les moniteurs signalent les élèves absents | Dans le périmètre | Demandé |
| La gérante gère les véhicules | Dans le périmètre, à préciser | Le mot « gérer » est trop vague |
| La gérante suit les heures de chaque élève | Dans le périmètre | Demandé |
| Pas de réservation si le moniteur n'est pas disponible | Règle | Sa disponibilité doit être vérifiée |
| Un élève ne prend pas trop de leçons par jour | Règle à préciser | Aucun nombre donné |
| Un moniteur ne doit pas être surchargé | Règle à préciser | Aucun seuil donné |
| Les élèves proches de l'examen s'entraînent davantage | Besoin à préciser | Aucun critère donné |
| Les absences sans prévenir sont sanctionnées | Règle à préciser | Ni délai ni sanction précisés |
| Les moniteurs ont une pause à midi | Règle à préciser | Ni durée ni horaires |
| Les leçons s'enchaînent sans trou | Objectif | À définir et à mesurer |
| Le site est fiable et simple à utiliser | Exigence non fonctionnelle à préciser | Aucun critère de vérification |
| Chaque élève a un compte personnel | Hypothèse | Le mode d'identification n'est pas décrit |
| Chaque voiture est affectée à un moniteur | Hypothèse | 3 voitures pour 4 moniteurs, sans explication |
| Durée d'une leçon | Point ouvert | Non indiquée |
| Nombre maximum de leçons par élève et par jour | Point ouvert | « Trop de leçons » n'est pas chiffré |
| Charge maximum d'un moniteur | Point ouvert | Non définie |
| Durée et horaires de la pause de midi | Point ouvert | Non précisés |
| Règles d'utilisation des 3 voitures | Point ouvert | Non expliquées |
| Délai pour prévenir d'une absence et sanctions | Point ouvert | Non précisés |
| Opérations de gestion des véhicules | Point ouvert | Le mot « gérer » doit être détaillé |
| Comment repérer les élèves proches de l'examen | Point ouvert | Aucun critère |

Une hypothèse n'est pas une exigence. Tant qu'elle n'est pas confirmée, c'est aussi une question pour le client.

### Q6 — Un élément hors périmètre

Le paiement en ligne. La demande parle de réservation et de suivi des heures, pas de paiement. Le client ne l'a pas refusé, il ne l'a simplement pas demandé : on le laisse de côté, et il faudrait son accord pour l'ajouter.

## Partie 3 — Premières exigences

### Q7 — Exigences fonctionnelles et non fonctionnelles

| ID | Exigence | Type | Phrase de la demande |
|---|---|---|---|
| REQ-F-01 | Le système doit permettre à un élève de réserver une leçon avec un moniteur. | F | Les élèves réservent une leçon sans passer par le bureau. |
| REQ-F-02 | Le système doit permettre à la secrétaire de gérer les leçons des élèves qui appellent. | F | La secrétaire gère les leçons des élèves qui appellent. |
| REQ-F-03 | Le système doit permettre à un moniteur de consulter son planning. | F | Les moniteurs veulent consulter leur planning. |
| REQ-F-04 | Le système doit permettre à un moniteur de signaler qu'un élève ne s'est pas présenté. | F | Les moniteurs signalent les élèves qui ne viennent pas. |
| REQ-F-05 | Le système doit permettre à la gérante de suivre les heures de conduite de chaque élève. | F | La gérante veut suivre les heures de chaque élève. |
| REQ-NF-01 | Le site doit être fiable. | NF | Le site doit être fiable et simple à utiliser. |
| REQ-NF-02 | Le site doit être simple à utiliser. | NF | Le site doit être fiable et simple à utiliser. |

Les règles sur les disponibilités, les pauses, les limites par jour et les absences ne sont pas encore des exigences : il manque des chiffres.

### Q8 — Critique de deux exigences proposées

**REQ-F-06 : « Le système doit permettre à la gérante de gérer les véhicules. »**

- Problème : « gérer » ne dit pas quoi faire. Ajouter une voiture ? La déclarer indisponible ? Suivre son état ?
- Correction : on n'invente pas les opérations. On garde le besoin et on demande au client : « Que doit pouvoir faire la gérante avec les véhicules ? »

**REQ-NF-03 : « Le site doit être accessible depuis un ordinateur et un smartphone. »**

- Problème : la demande parle d'un site web, pas des appareils. Le smartphone est une précision que personne n'a donnée.
- Correction : on demande au client : « Depuis quels appareils le site doit-il fonctionner ? »

### Q9 — Pourquoi « simple à utiliser » n'est pas vérifiable

Parce que c'est une opinion : il n'y a ni indicateur, ni valeur cible, ni test. Deux personnes peuvent juger différemment le même site.

Questions pour le client :

- Combien de temps au maximum pour réserver une leçon ?
- Combien d'étapes au maximum ?
- Un nouvel utilisateur doit-il pouvoir s'en servir sans explication ?
- Quels utilisateurs faut-il tester : élèves, moniteurs, secrétaire, gérante ?

## Partie 4 — Analyse des propositions de l'IA

### Q10 — Classement des propositions

| Proposition de l'IA | Décision | Pourquoi |
|---|---|---|
| Préciser les conflits entre moniteurs, voitures et créneaux | Acceptée | La disponibilité du moniteur doit être vérifiée, celle des voitures aussi (3 voitures seulement) |
| Créer un compte personnel pour chaque élève | À valider | La réservation en ligne est demandée, pas la façon de s'identifier |
| Permettre l'annulation et la modification des réservations | À valider | Non mentionné dans la demande |
| Préciser les opérations de gestion des véhicules | Acceptée | « Gérer » est trop vague |
| Envoyer un e-mail de confirmation et un rappel 24 h avant | Rejetée | Non demandé : les e-mails et le délai de 24 h sont inventés |
| Obliger la secrétaire à valider chaque réservation en ligne | À valider | Rien n'est dit sur la validation |
| Fixer une limite de leçons par jour pour chaque élève | Acceptée | Le client parle de « trop de leçons » sans donner de nombre |
| Développer une application mobile native | Rejetée | Le besoin est un site web |
| Définir les règles d'utilisation des voitures | À valider | Le client ne les a pas données |
| Définir la charge maximum et la pause des moniteurs | Acceptée | La surcharge et la pause sont évoquées sans chiffres |
| Ajouter le paiement en ligne | Rejetée | Non mentionné dans la demande |
| Définir des indicateurs de fiabilité et de simplicité | Acceptée | Le client veut un site fiable et simple, sans critère |

« Acceptée » veut dire qu'on creuse le sujet. Toute règle nouvelle doit quand même être confirmée par le client.

### Q11 — Une proposition crédible mais inventée

L'e-mail de confirmation avec un rappel 24 h avant la leçon.

Elle a l'air bonne : les rappels existent partout et peuvent réduire les oublis. Mais le client ne l'a pas demandée. L'accepter sans vérifier ajouterait du travail (adresses e-mail, envoi, tests) et peut-être des coûts. Une idée utile n'est pas une exigence : on la garde comme question pour le client.

### Q12 — Une ambiguïté repérée

Les 3 voitures et les 4 moniteurs. Le sujet ne dit pas si chaque voiture a un moniteur, ou si les voitures sont partagées, ni comment on vérifie qu'une voiture est libre. C'est important pour qu'une même voiture ne serve pas à deux leçons en même temps.

Question au client : « Comment les trois voitures sont-elles réparties entre les quatre moniteurs ? »

## Traçabilité

| Besoin | Objectif | Exigence | Phrase de la demande |
|---|---|---|---|
| Éviter les conflits de réservation | OBJ-01 | REQ-F-01 + règle de disponibilité à préciser | Ne jamais réserver si le moniteur n'est pas disponible |
| Réduire les périodes sans leçon | OBJ-02 | Indicateur et règle à définir avec le client | Les leçons s'enchaînent sans trou |
| Suivre les heures des élèves | — | REQ-F-05 | La gérante veut suivre les heures de chaque élève |
| Réserver sans passer par le bureau | — | REQ-F-01 | Les élèves réservent directement |

## Questions envoyées au client

1. Quelle est la durée d'une leçon ?
2. Combien de leçons un élève peut-il prendre par jour au maximum ?
3. Combien de leçons un moniteur peut-il donner par jour ou par semaine au maximum ?
4. Quelle est la durée de la pause de midi, et à quelle heure ?
5. Comment les trois voitures sont-elles réparties entre les quatre moniteurs ? Sont-elles partagées ?
6. Que doit pouvoir faire la gérante avec les véhicules ?
7. Comment repère-t-on les élèves proches de l'examen, et combien de leçons en plus peuvent-ils prendre ?
8. Combien de temps avant une leçon faut-il prévenir d'une absence, et quelle sanction en cas d'absence sans prévenir ?
9. Une réservation en ligne est-elle confirmée tout de suite, ou la secrétaire doit-elle la valider ?
10. Un élève peut-il annuler ou modifier une leçon ? Dans quelles conditions ?
11. Que veut dire « sans trou dans le planning » ? Quel intervalle est acceptable ?
12. Depuis quels appareils le site doit-il fonctionner ?
13. Comment mesurer que le site est fiable et simple à utiliser ?
