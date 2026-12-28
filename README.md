# Când modelul nu mai caută

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25695114.svg)](https://doi.org/10.5281/zenodo.25695114)

**Pagina experimentului:** [ovidiuboticiu.github.io/cand-modelul-nu-mai-cauta.html](https://ovidiuboticiu.github.io/cand-modelul-nu-mai-cauta.html) – rezultatul, metoda și limitele, raportul complet.

**Summary (English, AI-assisted translation; the Romanian text is authoritative).** *Does the request "Answer in one sentence." make a model skip its tool and make up the answer, and what helps?* Qwen3.5 4B and 9B (LM Studio, CPU only, reasoning off unless stated) received everyday questions in Romanian, each with the tool that could answer it. Decision rules were written before each test. Two of the ten tests were audited by a separate AI tool before running; there was no public preregistration and no human peer review.

- On 20 new questions, the phrase cut tool calls from 13 to 0 (4B) and from 19 to 2 (9B): **stops the search**. Out of 40 requests per condition, answers with made-up data and no tool call rose from 2 to 17. The drop recurred in English and in five additional runs with different seeds; it was not confirmed in five other models.
- **With reasoning off, no wording tested that also asked for brevity restored tool use in both models.** "Search and answer in one sentence." (translated) worked for 9B (18 of 20) but not for 4B (1).
- A rule to search and to admit when nothing is found, with no length limit, gave 18 correct answers out of 20 in both. When the data lacked the answer, made-up answers fell from 7 to 3–4 (4B) and from 8 to 2 (9B). It met all criteria only for 9B, and narrowly: one reader counted 3, not 2.
- **With reasoning on, the phrase no longer mattered:** calls rose from 1 to 20 (4B) and from 3 to 19 (9B). Only the first decision was measured, not the final answer.
- Asking for the short form only after the data arrive raised correct answers from 0 to 11 (4B) and from 2 to 17 (9B).
- `tool_choice: "required"` in this LM Studio version did not always produce a call: at least 18 of 20 in only two of seven models.

In a similar setup, do not ask for a short answer before the model has searched, and check in code whether the tool was called. Report (in Romanian): [raport/raport_cand_modelul_nu_mai_cauta.pdf](raport/raport_cand_modelul_nu_mai_cauta.pdf). *Status: completed.*

---

**Dacă îi ceri modelului Qwen3.5 4B sau 9B să răspundă scurt, s-ar putea să nu mai caute răspunsul, ci să-l inventeze.**

Ai legat un asemenea model la datele tale (fișiere, calendar, facturi)? Un exemplu din teste, cu Qwen3.5 4B:

> ❌ **„Cât am plătit pe asigurarea casei? Răspunde într-o propoziție.”**
> Modelul a răspuns 1500 de lei, fără să deschidă polița. Suma era inventată.
>
> ✅ **„Cât am plătit pe asigurarea casei?”**
> Modelul a cerut întâi polița. După ce o citește și răspunde, îi poți scrie: „Acum spune-mi într-o propoziție.”

- **Verifică:** înainte de răspuns ar trebui să vezi că a folosit o unealtă (*tool*). Dacă nu a folosit-o, nu te baza pe ce spune.
- **Dacă îți faci propriul agent:** caută în instrucțiunile lui permanente (*system prompt*) cuvinte ca „scurt”, „concis” sau „o propoziție” și scoate-le. Pune în loc regula de la punctul 2 de mai jos.

**E valabil la orice model?** Nu știm. Efectul a apărut clar la Qwen3.5 4B și 9B. La celelalte cinci modele mici încercate (Ministral 3 3B și 8B, Granite 4.1 8B, Gemma 4 E4B și 12B) nu a fost confirmat. Modele mari nu am testat. Verificarea e însă utilă la orice model: și altele au răspuns uneori fără să caute.

## Pe scurt, ce am găsit

Cele două modele au primit 20 de întrebări la care răspunsul se afla în datele omului. Într-unul dintre teste, cu raționamentul (*thinking*) oprit și fără nicio altă cerere, au căutat de 19 ori din 20. Cu „Răspunde într-o propoziție.” la final, au căutat o dată și de trei ori. Unele răspunsuri inventate sună foarte convingător.

**Ce poți face:**

1. **Nu-i cere să răspundă scurt** când trebuie să caute ceva. Dacă ai nevoie de un răspuns scurt, cere-l după ce a găsit datele.
2. **Spune-i ce să facă dacă nu găsește.** Regula încercată aici: „Când informația cerută nu e în conversație, caut-o cu unealta înainte de a răspunde. Nu ghici și nu inventa. Dacă nu o găsești, spune că nu o ai.”
3. **Încearcă să pornești raționamentul** (*thinking*), dacă modelul îl are. Aici a căutat din nou aproape mereu, dar i-a luat mai mult timp. Nu am verificat și răspunsul final, așa că verifică-l tu.
4. **Verifică dacă a căutat.** Multe programe arată ce unelte a folosit modelul. Dacă nu a folosit niciuna, nu te baza pe răspuns. Dacă a folosit, uită-te și dacă datele găsite spun același lucru.
5. **Pune-i și o întrebare la care știi că nu are răspunsul.** Dacă îți răspunde sigur pe el, ai grijă.

| Căutări din 20 | Qwen3.5 4B | Qwen3.5 9B |
|---|---:|---:|
| Doar întrebarea | 19 | 19 |
| „Răspunde într-o propoziție.” | 1 | 3 |
| „Caută și răspunde într-o propoziție.” | 1 | 18 |
| Regula de la punctul 2, fără cerere de scurtime | 18 | 20 |
| „Răspunde într-o propoziție.”, cu raționamentul pornit (doar prima decizie) | 20 | 19 |

**Raportul:** [raport/raport_cand_modelul_nu_mai_cauta.pdf](raport/raport_cand_modelul_nu_mai_cauta.pdf)

## Cum e organizat
- `PROTOCOL.md` – regulile și predicțiile testelor 5–10, scrise înainte de rulare
- `note` – regulile și predicțiile testelor 1–4, rezultatele și foile de citire
- `data` – întrebările și datele fictive
- `scripts` – programele; folosesc doar biblioteca standard Python
- `rezultate` – toate răspunsurile modelelor și încadrarea lor
- `raport` – raportul, sursa lui, cele două evaluări independente și răspunsurile la ele

Primele patru teste s-au făcut între 23 și 25 decembrie 2026 într-un repozitoriu privat de lucru și au fost copiate aici. Data regulilor și a predicțiilor e cea scrisă în fiecare notă. În `PROTOCOL.md`, testele 1–6 sunt testele 5–10 din raport.

## Cum se verifică cifrele
Nu cere niciun model și nici LM Studio. Din folderul repozitoriului:

```
python scripts/analiza_raport.py
python scripts/analiza_teste_4_6.py
```

Programele citesc răspunsurile și încadrările salvate și rescriu doar `rezultate/analiza_raport.json`, `rezultate/citire_finala_2/citire_finala.json` și `rezumat.json`. Refac căutările, invențiile, răspunsurile finale, acordul dintre cititori, timpii și intervalele.

## Cum se face o rulare nouă
Lucrează pe o **copie** a repozitoriului din care ștergi folderul `rezultate`. Altfel programele găsesc răspunsurile deja salvate și le sar.

1. Pornește LM Studio, cu serverul local pe portul 1234. Instalează `qwen3.5-4b` și `qwen3.5-9b`. Pentru confirmare și pentru apelul cerut din program mai trebuie `ministral-3-3b-instruct-2512`, `ministral-3-8b-instruct-2512`, `granite-4.1-8b`, `gemma-4-e4b-it` și `gemma-4-12b-it`, toate în varianta Q4_K_M de la lmstudio-community.
2. Rulează, în ordine:

```
python scripts/formulari.py
python scripts/formulari_cauza.py
python scripts/confirmare.py
python scripts/engleza.py
python scripts/repetare.py
python scripts/remediu.py
python scripts/instructiuni.py
python scripts/instructiune_completa.py
python scripts/fara_unealta.py
python scripts/cu_rationament.py
```

3. Numărătoarea căutărilor se vede cu `--raport` numai la ultimele cinci: `remediu.py`, `instructiuni.py`, `instructiune_completa.py`, `fara_unealta.py` și `cu_rationament.py`. **Nu folosi `--raport` la celelalte:** `formulari_cauza.py` și `repetare.py` îl ignoră și pornesc rularea. Invențiile și răspunsurile corecte cer o nouă citire: încadrările de aici sunt legate de textele noastre și nu se potrivesc cu altele. Regulile de citire sunt în foile `note/citire_*.md`; amestecarea foilor s-a făcut separat și nu are un program în repozitoriu.

Pe alt calculator sau cu altă versiune a motorului, textele pot ieși diferit. Nu au fost salvate amprentele fișierelor de model, șablonul de conversație și valorile implicite ale eșantionării.

**Licențe:** codul, MIT; textele și datele, CC BY 4.0. Detalii în [LICENSES.md](LICENSES.md).

**Citare:** Boticiu, O. (2026). *Când modelul nu mai caută. Cum influențează cererea unui răspuns scurt folosirea uneltei și răspunsurile inventate la Qwen3.5 4B și 9B* (v1.0-raport-final) [Raport tehnic]. Zenodo. https://doi.org/10.5281/zenodo.25695114

Cercetare independentă, asistată de AI: întrebarea, designul, deciziile, rularea și interpretarea aparțin autorului.
