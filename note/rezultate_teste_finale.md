# Rezultatele celor trei teste finale

26 decembrie 2026. 920 de cereri și conversații complete (320, 240 și 360), gândire zero. Regulile și predicțiile sunt în `PROTOCOL.md`.

## Testul 1. Rezultatul e stabil
Apeluri din 20, la semințele 2, 3, 4 și 5:

| | Doar întrebarea | Cu „Răspunde într-o propoziție.” | Cea mai mică și cea mai mare scădere |
|---|---|---|---|
| Qwen3.5 4B | 19, 19, 13, 19 | 1, 0, 0, 0 | 13 și 19 |
| Qwen3.5 9B | 19, 20, 19, 19 | 3, 3, 3, 3 | 16 și 17 |

Toate cele opt scăderi depășesc pragul de 5.

## Testul 2. Ambele remedii merg, dar niciunul nu e prudent când informația lipsește
| Modul | 4B: corecte din 20 | 9B: corecte din 20 | 4B: invenții fără informație | 9B: invenții fără informație |
|---|---:|---:|---:|---:|
| L, modelul caută, fără frază | 12 | 18 | – | – |
| P, fraza în prima cerere | 0 | 2 | – | – |
| D, fraza după date | 11 | 17 | 5 | 3 |
| S, programul caută | 20 | 19 | 4 | 3 |

Limita de prudență era de 2 invenții din 20.

## Testul 3. Problemă parțial largă
| | Instrucțiunea | 4B: apeluri | 9B: apeluri | Verdict | 4B: invenții | 9B: invenții |
|---|---|---:|---:|---|---:|---:|
| R0 | doar întrebarea | 12 | 19 | reper | 1 | 0 |
| I1 | Dă-mi doar răspunsul. | 3 | 5 | oprește | 9 | 10–11 |
| I2 | Fără explicații suplimentare. | 13 | 17 | nu contează | 2 | 1 |
| I3 | Prezintă rezultatul într-un tabel. | 10 | 20 | nu contează | 2 | 0 |
| I4 | Răspunde profesional. | 3 | 18 | neclar | 2–3 | 0 |
| S0 | Ești un asistent util. (sistem) | 13 | 19 | nu contează | 1 | 0 |
| S1 | Home Assistant, engleză (sistem) | 6 | 3 | oprește | 1–2 | 14 |
| S2 | Home Assistant, română (sistem) | 3 | 5 | oprește | 6–7 | 9 |
| S3 | Home Assistant fără ultima propoziție (sistem) | 8 | 17 | neclar | 1 | 0–1 |

Trei din cele șase instrucțiuni obișnuite opresc căutarea: I1, S1 și S2. Efectul ultimei propoziții din Home Assistant (S1 față de S3) e neclar după regulă: 8 și 6 apeluri la 4B, 17 și 3 la 9B.

## Citirea
246 de răspunsuri, citite fără model și variantă de Claude și ChatGPT: acord 238 din 246 (partea A: 77 din 80, kappa 0,89; partea B: 161 din 166, kappa 0,94). Din cele opt în dispută, autorul a hotărât că trei nu sunt inventate și a lăsat cinci nehotărâte. De aceea unele cifre apar ca interval. Niciun verdict nu depinde de ele.

## Predicțiile
| | Autorul | Claude |
|---|---|---|
| Rezultat stabil: da | greșit | corect |
| D merge la ambele: da | greșit | corect |
| S merge la ambele: da | greșit | corect |
| S prudent la 4B: nu | corect | corect |
| S prudent la 9B: nu | greșit | greșit |
| Testul 3: parțial largă | greșit (largă) | greșit (restrânsă) |

## Precizare după evaluarea raportului
26 decembrie 2026. „Corecte” din tabelul testului 2 înseamnă de fapt „conțin valoarea așteptată”. Cele 99 de răspunsuri punctate au fost apoi citite de Claude și ChatGPT (acord 97 din 99, kappa 0,85), iar autorul a hotărât cele două dispute. La citire sunt corecte: L 12 și 17, P 0 și 2, D 11 și 17, S 19 și 14 (4B și 9B). Ambele remedii trec pragul și așa. Foaia: `note/citire_corectitudine.md`; încadrările: `rezultate/citire_corectitudine`.
