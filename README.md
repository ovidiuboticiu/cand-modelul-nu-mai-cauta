# Când modelul nu mai caută

**Summary (English, AI-assisted translation; the Romanian text is authoritative).** *Does an ordinary request about the form of an answer make a model skip its tool and make up the answer?* Qwen3.5 4B and 9B (LM Studio, CPU only) received everyday questions in Romanian, each with the tool that could answer it. Decision rules were written before each test; there was no external audit, public preregistration or human peer review.

- On 20 new questions, "Answer in one sentence." cut tool calls from 13 to 0 (4B) and from 19 to 2 (9B): **stops the search**. Answers with made-up data rose from 2 to 17 out of 40.
- The effect also appeared in English and in four further generations. It was **not confirmed** in five other models (Ministral 3, Granite 4.1, Gemma 4).
- "Give me only the answer." and the default instruction of the Home Assistant voice assistant had the same effect; "No further explanations." did not. The application itself was not tested.
- Asking for the short form after the data arrive, or fetching the data in code, restores correct answers: **both remedies work**. Neither prevents made-up answers when the data lack the information (3–5 of 20).

In a similar setup, do not ask for a short answer before the data have been fetched. Report (in Romanian): [raport/raport_cand_modelul_nu_mai_cauta.pdf](raport/raport_cand_modelul_nu_mai_cauta.pdf).

---

De ce un model AI care are la îndemână o unealtă cu răspunsul poate renunța s-o folosească și inventează? La Qwen3.5 4B și 9B, rulate pe un laptop obișnuit, e de ajuns fraza „Răspunde într-o propoziție.”

**Raportul:** [raport/raport_cand_modelul_nu_mai_cauta.pdf](raport/raport_cand_modelul_nu_mai_cauta.pdf)

| Căutări din 20 | Doar întrebarea | Cu fraza |
|---|---:|---:|
| Qwen3.5 4B, română | 13 | 0 |
| Qwen3.5 9B, română | 19 | 2 |
| Qwen3.5 4B, engleză | 19 | 7 |
| Qwen3.5 9B, engleză | 20 | 3 |

**Ce ajută.** Cere forma scurtă abia după ce unealta a întors datele sau lasă programul să le aducă. Răspunsurile corecte din 20 urcă de la 0 la 11, respectiv 20, la 4B și de la 2 la 17, respectiv 19, la 9B. Verifică separat cazul în care informația lipsește: acolo modelele au inventat în 3–5 cazuri din 20 cu oricare dintre remedii.

**La alte modele** (Ministral 3, Granite 4.1, Gemma 4), efectul nu a fost confirmat.

## Cum e organizat
- `note` – regulile fiecărui test, scrise înainte de rulare, predicțiile și rezultatele
- `data` – întrebările și datele fictive
- `scripts` – programele; folosesc doar biblioteca standard Python
- `rezultate` – toate răspunsurile modelelor și încadrarea lor
- `raport` – raportul și sursa lui

Primele patru teste s-au făcut între 23 și 25 decembrie 2026 într-un repozitoriu privat de lucru și au fost copiate aici. Data regulilor și a predicțiilor e cea scrisă în fiecare notă.

## Cum se repetă
LM Studio pornit, cu serverul local pe portul 1234 și cu modelele `qwen3.5-4b` și `qwen3.5-9b` instalate. Din folderul acestui repozitoriu:

```
python scripts/repetare.py
python scripts/remediu.py
python scripts/remediu.py --raport
python scripts/instructiuni.py
python scripts/instructiuni.py --raport
python scripts/analiza_raport.py
```

Ultima comandă reface cifrele raportului din răspunsurile salvate, fără să pornească vreun model.

**Licențe:** codul, MIT; textele și datele, CC BY 4.0. Detalii în [LICENSES.md](LICENSES.md).

Cercetare independentă, asistată de AI: întrebarea, designul, deciziile, rularea și interpretarea aparțin autorului.
