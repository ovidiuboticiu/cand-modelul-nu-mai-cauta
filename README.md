# Când modelul nu mai caută

De ce un model AI care are la îndemână o unealtă cu răspunsul poate renunța s-o folosească și inventează? La Qwen3.5 4B și 9B, rulate pe un laptop obișnuit, e de ajuns fraza „Răspunde într-o propoziție.”

*În lucru: urmează trei teste (`PROTOCOL.md`) și raportul.*

| Căutări din 20 | Doar întrebarea | Cu fraza |
|---|---:|---:|
| Qwen3.5 4B, română | 13 | 0 |
| Qwen3.5 9B, română | 19 | 2 |
| Qwen3.5 4B, engleză | 19 | 7 |
| Qwen3.5 9B, engleză | 20 | 3 |

## Cum e organizat
- `note` – regulile fiecărui test, scrise înainte de rulare, predicțiile și rezultatele
- `data` – întrebările și datele fictive
- `scripts` – programele; folosesc doar biblioteca standard Python
- `rezultate` – toate răspunsurile modelelor și încadrarea lor

Primele patru teste s-au făcut între 23 și 25 decembrie 2026 într-un repozitoriu privat de lucru și au fost copiate aici. Data regulilor și a predicțiilor e cea scrisă în fiecare notă.

## Cum se repetă
LM Studio pornit, cu serverul local pe portul 1234 și cu modelele `qwen3.5-4b` și `qwen3.5-9b` instalate. Din folderul acestui repozitoriu:

```
python scripts/repetare.py
python scripts/remediu.py
python scripts/remediu.py --raport
python scripts/instructiuni.py
python scripts/instructiuni.py --raport
```

Cercetare independentă, asistată de AI: întrebarea, designul, deciziile, rularea și interpretarea aparțin autorului.
