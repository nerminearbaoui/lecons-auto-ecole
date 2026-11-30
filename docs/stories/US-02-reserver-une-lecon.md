# US-02 — Réserver une leçon

En tant qu'élève, je veux réserver une leçon de conduite avec un moniteur
afin de planifier ma conduite sans passer par le bureau.

**Exigences liées :** REQ-F-01, RM-01 à RM-10

## Règles

- RM-01 : leçons du lundi au samedi (R4)
- RM-02 : leçon d'1 heure, à l'heure pile, début entre 8h00 et 18h00 (R3, R4)
- RM-03 : réservation au plus 14 jours à l'avance, jour 14 inclus (R4)
- RM-04 : élève : 2 leçons par jour au plus ; 3 pendant les 7 jours avant son examen, sans le jour de l'examen (R4, R6)
- RM-05 : moniteur : 7 leçons par jour au plus (R4)
- RM-06 : un moniteur ne donne jamais les leçons de 12h00 et de 13h00 le même jour (R10)
- RM-07 : un moniteur ou une voiture ne fait jamais deux leçons en même temps (R3)
- RM-08 : une voiture n'est pas libre pendant son entretien, dates incluses (R3, R5)
- RM-09 : un élève marqué absent ne réserve plus pendant 14 jours (R7)
- RM-10 : la leçon est confirmée immédiatement ; la voiture est attribuée par l'application (R1)

## Exemples

Situation (rétablie avant chaque exemple) : aujourd'hui = lundi 2 mars 2026 ; 4 moniteurs (M1 à M4), 3 voitures (V1 à V3).

- Mardi 3 mars à 10h00 : M1 (V1), M2 (V2) et M3 (V3) ont chacun une leçon (les 3 voitures sont prises, M4 est libre).
- Mercredi 4 mars : M2 a une leçon à 12h00.
- Jeudi 5 mars : M3 a 7 leçons (8h, 9h, 10h, 11h, 12h, 14h, 15h).
- Vendredi 6 mars : Lina a 2 leçons (8h, 9h).
- Vendredi 13 mars et samedi 14 mars : Yanis a 2 leçons à 8h et 9h chaque jour ; son examen est le 21 mars.
- Lundi 9 mars et mercredi 11 mars à 9h00 : V1 et V2 sont prises ; V3 est en entretien du 9 au 10 mars inclus.
- Hugo a été marqué absent le 17 février ; Ines le 16 février.

| #  | Demande                                          | Décision | Code HTTP | Règle                                   |
|----|--------------------------------------------------|----------|-----------|-----------------------------------------|
| 1  | Sami, M4, mercredi 4 mars 14h00                  | Acceptée | 201       | — (voiture attribuée)                   |
| 2  | Sami, M1, mardi 3 mars 10h00                     | Refusée  | 409       | RM-07 : moniteur occupé                 |
| 3  | Sami, M4, mardi 3 mars 10h00                     | Refusée  | 409       | RM-07 / RM-08 : aucune voiture libre    |
| 4  | Sami, M2, mercredi 4 mars 13h00                  | Refusée  | 409       | RM-06 : pause (12h00 déjà donnée)       |
| 5  | Sami, M3, jeudi 5 mars 16h00                     | Refusée  | 409       | RM-05 : 8e leçon du moniteur            |
| 6  | Lina, M4, vendredi 6 mars 16h00                  | Refusée  | 409       | RM-04 : 3e leçon de la journée          |
| 7  | Yanis, M4, samedi 14 mars 10h00                  | Acceptée | 201       | RM-04 : 3e leçon permise (période d'examen) |
| 8  | Yanis, M4, vendredi 13 mars 10h00                | Refusée  | 409       | RM-04 : la période d'examen commence le 14 |
| 9  | Sami, M4, dimanche 8 mars 10h00                  | Refusée  | 400       | RM-01 : dimanche                        |
| 10 | Sami, M4, lundi 9 mars 7h00                      | Refusée  | 400       | RM-02 : avant 8h00                      |
| 11 | Sami, M4, lundi 9 mars 19h00                     | Refusée  | 400       | RM-02 : après 18h00 (dernier début)     |
| 12 | Sami, M4, mercredi 4 mars 18h00                  | Acceptée | 201       | RM-02 : dernière leçon de la journée    |
| 13 | Sami, M4, mercredi 4 mars 10h30                  | Refusée  | 400       | RM-02 : pas à l'heure pile              |
| 14 | Sami, M4, lundi 16 mars 10h00                    | Acceptée | 201       | RM-03 : 14e jour inclus                 |
| 15 | Sami, M4, mardi 17 mars 10h00                    | Refusée  | 409       | RM-03 : 15 jours à l'avance             |
| 16 | Hugo, M4, mercredi 4 mars 15h00                  | Refusée  | 409       | RM-09 : réserve de nouveau le 3 mars    |
| 17 | Ines, M4, mercredi 4 mars 15h00                  | Acceptée | 201       | RM-09 : réserve de nouveau dès aujourd'hui |
| 18 | Sami, M4, lundi 9 mars 9h00                      | Refusée  | 409       | RM-08 : V3 en entretien                 |
| 19 | Sami, M4, mercredi 11 mars 9h00                  | Acceptée | 201       | RM-08 : V3 libre le lendemain de l'entretien |

## Critères d'acceptation

- [ ] Étant donné que M4 et les voitures sont libres le mercredi 4 mars à 14h00, quand Sami réserve M4 à ce créneau, alors la leçon est confirmée (201) avec une voiture attribuée.
- [ ] Étant donné que Lina a déjà 2 leçons le vendredi 6 mars, quand elle demande une 3e leçon ce jour-là, alors la demande est refusée (409) avec un message sur la limite de 2 leçons par jour.
- [ ] Étant donné que Yanis passe son examen le 21 mars et a 2 leçons le samedi 14 mars, quand il demande une 3e leçon ce jour-là, alors elle est confirmée (201).
- [ ] Quand Sami demande une leçon le dimanche 8 mars à 10h00, alors la demande est refusée (400) avec un message indiquant que les leçons ont lieu du lundi au samedi.
- [ ] Étant donné que V1 et V2 sont prises le lundi 9 mars à 9h00 et que V3 est en entretien, quand Sami demande M4 à ce créneau, alors la demande est refusée (409) car aucune voiture n'est libre.

## Questions ouvertes

- Un élève peut-il avoir deux leçons à la même heure avec deux moniteurs ? Hypothèse : non, refus (409).
- Peut-on réserver une leçon déjà commencée ou passée ? Hypothèse : non, refus (400).
- Que deviennent les leçons déjà réservées d'un élève après son absence ? Hypothèse : elles restent réservées.
- Une leçon annulée compte-t-elle dans les limites quotidiennes ? Hypothèse : non.
- Que devient une leçon déjà réservée si sa voiture passe en entretien ou est vendue ? Hypothèse : l'application interdit l'entretien tant qu'une leçon l'utilise.
- Un élève suspendu qui a un examen proche peut-il réserver ? Hypothèse : non, la suspension prime.
