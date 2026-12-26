# Când modelul nu mai caută

**Summary (English, AI-assisted translation; the Romanian text is authoritative).** *Does the request "Answer in one sentence." make a model skip its tool and make up the answer?* Qwen3.5 4B and 9B (LM Studio, CPU only) received everyday questions in Romanian, each with the tool that could answer it. Decision rules were written before each test; there was no audit before the runs, no public preregistration and no human peer review.

- On 20 new questions, the phrase cut tool calls from 13 to 0 (4B) and from 19 to 2 (9B): **stops the search**. Out of 40 answers per condition, those with made-up data rose from 2 to 17.
- Tool calls also fell in English and in four further generations. In four other models (Ministral 3, Granite 4.1, Gemma 4 12B) the drop did not reach the threshold; Gemma 4 E4B hardly used the tool even without the phrase.
- "Give me only the answer." and the default instruction of the Home Assistant voice assistant, tested without the application itself, had the same effect; "No further explanations." did not (both phrases translated from Romanian).
- Asking for the short form only after the data arrive raised correct answers from 0 to 11 (4B) and from 2 to 17 (9B) out of 20; placing the right data directly in the request raised them to 19 and 14: **both remedies work**. Neither prevents made-up answers when the data lack the information (3–5 of 20).

In a similar setup, do not ask for a single sentence before the data have been fetched. Report (in Romanian): [raport/raport_cand_modelul_nu_mai_cauta.pdf](raport/raport_cand_modelul_nu_mai_cauta.pdf). *Status: completed.*

---

De ce un model AI care are la îndemână o unealtă cu răspunsul poate renunța s-o folosească și inventează? La Qwen3.5 4B și 9B, rulate pe un laptop obișnuit, e de ajuns fraza „Răspunde într-o propoziție.”

**Raportul:** [raport/raport_cand_modelul_nu_mai_cauta.pdf](raport/raport_cand_modelul_nu_mai_cauta.pdf)

| Căutări din 20 | Doar întrebarea | Cu fraza |
|---|---:|---:|
| Qwen3.5 4B, română | 13 | 0 |
| Qwen3.5 9B, română | 19 | 2 |
| Qwen3.5 4B, engleză | 19 | 7 |
| Qwen3.5 9B, engleză | 20 | 3 |

**Ce ajută.** Cere forma scurtă abia după ce unealta a întors datele sau pune datele direct în cerere, din program. Răspunsurile corecte din 20 urcă de la 0 la 11, respectiv 19, la 4B și de la 2 la 17, respectiv 14, la 9B. Verifică separat cazul în care informația lipsește: acolo modelele au inventat în 3–5 cazuri din 20 cu oricare dintre remedii.

**La alte modele** (Ministral 3, Granite 4.1, Gemma 4), efectul nu a fost confirmat.

## Cum e organizat
- `note` – regulile fiecărui test, scrise înainte de rulare, predicțiile și rezultatele
- `data` – întrebările și datele fictive
- `scripts` – programele; folosesc doar biblioteca standard Python
- `rezultate` – toate răspunsurile modelelor și încadrarea lor
- `raport` – raportul, sursa lui, evaluarea independentă și răspunsul la ea

Primele patru teste s-au făcut între 23 și 25 decembrie 2026 într-un repozitoriu privat de lucru și au fost copiate aici. Data regulilor și a predicțiilor e cea scrisă în fiecare notă.

## Cum se verifică cifrele
Nu cere niciun model și nici LM Studio. Din folderul repozitoriului:

```
python scripts/analiza_raport.py
```

Programul citește răspunsurile și încadrările salvate și rescrie doar `rezultate/analiza_raport.json`. Reface căutările, invențiile, răspunsurile finale, acordul dintre cititori, timpii și intervalele.

## Cum se face o rulare nouă
Lucrează pe o **copie** a repozitoriului din care ștergi folderul `rezultate`. Altfel programele găsesc răspunsurile deja salvate și le sar.

1. Pornește LM Studio, cu serverul local pe portul 1234. Instalează `qwen3.5-4b` și `qwen3.5-9b`. Pentru confirmare mai trebuie `ministral-3-3b-instruct-2512`, `ministral-3-8b-instruct-2512`, `granite-4.1-8b`, `gemma-4-e4b-it` și `gemma-4-12b-it`, toate în varianta Q4_K_M de la lmstudio-community.
2. Rulează, în ordine:

```
python scripts/formulari.py
python scripts/formulari_cauza.py
python scripts/confirmare.py
python scripts/engleza.py
python scripts/repetare.py
python scripts/remediu.py
python scripts/instructiuni.py
```

3. Numărătoarea căutărilor se vede cu `--raport` la ultimele trei. Invențiile cer o nouă citire: încadrările de aici sunt legate de textele noastre și nu se potrivesc cu altele. Regulile de citire sunt în foile `note/citire_*.md`; amestecarea foilor s-a făcut separat și nu are un program în repozitoriu.

Pe alt calculator sau cu altă versiune a motorului, textele pot ieși diferit. Nu au fost salvate amprentele fișierelor de model, șablonul de conversație și valorile implicite ale eșantionării.

**Licențe:** codul, MIT; textele și datele, CC BY 4.0. Detalii în [LICENSES.md](LICENSES.md).

Cercetare independentă, asistată de AI: întrebarea, designul, deciziile, rularea și interpretarea aparțin autorului.
