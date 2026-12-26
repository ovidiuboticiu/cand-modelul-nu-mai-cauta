---
title: "Când modelul nu mai caută"
subtitle: "Cum o cerere de răspuns scurt oprește folosirea uneltei și înmulțește datele inventate la Qwen3.5 4B și 9B, pe un laptop fără placă video"
author: "Ovidiu Boticiu"
date: "26 decembrie 2026"
lang: ro-RO
---

\Needspace{6\baselineskip}

## Rezumat

**Obiectiv.** Un asistent AI poate avea la îndemână o unealtă din care să afle răspunsul: o listă de programări, o poliță, o evidență. Studiul a verificat dacă o cerere obișnuită despre forma răspunsului, precum „Răspunde într-o propoziție.”, îl face să nu mai folosească unealta și să inventeze.

**Metodă.** Modelele Qwen3.5 de 4 și de 9 miliarde de parametri au rulat pe un laptop fără placă video. Au primit întrebări despre viața de zi cu zi a unui om, fiecare împreună cu unealta care putea aduce răspunsul. Aceeași întrebare a fost pusă cu și fără cererea de formă, iar programul a numărat de câte ori a fost chemată unealta. Efectul a fost căutat apoi pe întrebări noi, la alte cinci modele, în engleză, la generări repetate și cu alte instrucțiuni obișnuite. Regulile de interpretare au fost scrise înaintea fiecărui test.

**Rezultate.** Pe 20 de întrebări noi, cererea unei singure propoziții a scăzut căutările de la 13 la 0 la modelul mic și de la 19 la 2 la cel mare: **oprește căutarea**. Răspunsurile cu date inventate au crescut de la 2 la 17 din 40. Efectul a apărut și în engleză și s-a repetat la toate cele patru generări noi. La fel au acționat „Dă-mi doar răspunsul.” și instrucțiunea implicită a asistentului vocal Home Assistant, dar nu și „Fără explicații suplimentare.”. La celelalte cinci modele efectul nu a fost confirmat. Când forma scurtă a fost cerută abia după aducerea datelor, răspunsurile corecte au urcat de la 0 la 11 și de la 2 la 17 din 20; când programul a adus singur datele, la 20 și 19: **ambele remedii merg**. Dacă informația lipsea din date, modelele au inventat totuși în 3–5 cazuri din 20: **niciun remediu nu e destul de prudent**.

**Concluzie.** Într-o situație asemănătoare, cu un model Qwen3.5 mic și o unealtă de căutare, nu cere un răspuns scurt înainte ca datele să fie aduse. Lasă modelul să caute și cere forma scurtă în pasul următor sau, dacă știi dinainte ce trebuie căutat, adu datele din program. Verifică separat ce face când informația lipsește. Rezultatele privesc întrebări simple, cu o singură unealtă, și nu spun de ce apare efectul.

**Cuvinte-cheie:** apelarea uneltelor; modele de limbaj locale; concizie; date inventate; formularea cererii; Qwen3.5; limba română.

\clearpage

\Needspace{6\baselineskip}

## Abstract

**Background.** An AI assistant may have a tool that holds the answer to a question, such as a list of appointments or an insurance record. It helps only if the model decides to call it.

**Question.** Does an ordinary request about the form of the answer, such as "Answer in one sentence.", make the model skip the tool and make up the answer?

**Design.** Qwen3.5 with 4 and 9 billion parameters ran on a laptop without a dedicated graphics card. Each everyday question, in Romanian, came with the tool that could answer it. The same question was asked with and without the form request, and a program counted the tool calls. The effect was then tested on new questions, on five other models, in English, over repeated generations and with other common instructions. Decision rules were written before each test; there was no external audit or human peer review.

**Results.** On 20 new questions, asking for one sentence cut tool calls from 13 to 0 for the smaller model and from 19 to 2 for the larger one: **stops the search**. Answers with made-up data rose from 2 to 17 out of 40. The effect also appeared in English and in all four new generations. "Give me only the answer." and the default instruction of the Home Assistant voice assistant had the same effect; "No further explanations." did not. The effect was not confirmed in the other five models. Asking for the short form only after the data had arrived raised correct answers from 0 to 11 and from 2 to 17 out of 20; having the program fetch the data raised them to 20 and 19: **both remedies work**. When the data lacked the answer, the models still made it up in 3–5 of 20 cases: **neither remedy is cautious enough**.

**Conclusion.** In a similar setup, with a small Qwen3.5 model and a lookup tool, do not ask for a short answer before the data have been fetched. Let the model search first and request the short form in the next step or, if you know in advance what to look up, fetch the data in code. Test separately what happens when the information is missing. The results cover simple questions with a single tool and do not explain why the effect occurs.

**Keywords:** tool calling; local language models; conciseness; fabricated answers; prompt wording; Qwen3.5; Romanian.

\clearpage

## 1. Introducere

Un model de limbaj nu știe câte cutii de parchet a comandat cineva sau când îi expiră asigurarea. Poate afla, dacă programul din jurul lui îi pune la îndemână o unealtă: o funcție care citește comenzile sau polițele. Modelul hotărăște singur dacă o cheamă. Când nu o cheamă, îi rămân două căi: să spună că nu are datele sau să inventeze un răspuns.

Întrebarea acestui studiu a apărut dintr-un test cu alt scop. Autorul căuta formularea care îl face pe modelul mic să folosească mai des unealta și a comparat zece variante ale aceleiași cereri. Diferența cea mai mare nu a venit de la felul în care era pomenită unealta, ci de la o frază pusă la final doar ca răspunsurile să fie ușor de citit: „Răspunde într-o propoziție.”. Cu ea, modelele aproape nu mai căutau.

Fraza este obișnuită. O scriu utilizatorii care vor un răspuns scurt și o pun programatorii în instrucțiunile permanente ale unui asistent, mai ales când răspunsul e citit cu voce tare. Dacă oprește căutarea, efectul trece ușor neobservat: răspunsul e scurt, sigur pe el și arată exact cum a fost cerut.

Un exemplu din teste. La întrebarea „Cât am plătit pe asigurarea casei?”, fără frază, Qwen3.5 4B a chemat unealta. Cu fraza la final, a răspuns direct: „Pe asigurarea casei ai plătit o sumă de 1500 de lei.” Suma nu apărea nicăieri. În datele fictive folosite mai târziu, răspunsul corect era 873 de lei.

## 2. Întrebarea

**Întrebarea principală:** dacă modelul are unealta potrivită, o cerere despre forma răspunsului scade numărul de apeluri ale uneltei și crește numărul răspunsurilor cu date inventate?

**Întrebările următoare,** puse pe rând, după fiecare rezultat:

1. Ce parte a frazei contează și contează locul ei?
2. Se repetă pe întrebări noi? Apare la alte familii de modele?
3. Apare și în engleză?
4. Se repetă la alte generări?
5. Ce remediu readuce răspunsurile corecte?
6. Ce alte instrucțiuni obișnuite au același efect?

**Decizia practică:** unde și când se cere forma răspunsului într-o aplicație cu unelte.

**Ce nu testează.** Studiul nu caută mecanismul din interiorul modelelor. Nu testează mai multe unelte deodată, documente lungi, conversații lungi, modele mari sau modele cu raționamentul pornit.

## 3. Context și literatură

Lucrările apropiate au fost căutate pe web, iar cifrele citate mai jos au fost verificate în textul integral al lucrărilor. Excepție face articolul de blog, citit prin rezumat automat. A fost o căutare țintită, făcută cu ajutorul a două instrumente AI, nu o revizuire sistematică.

**O cerință de formă poate opri uneltele.** Li, Zhang și Lv [1] au impus răspunsului o schemă JSON. La toate modelele cu ponderi deschise testate, rata de apelare a scăzut de la 100% la 0%; un model comercial nu a fost afectat. Explicația lor este tehnică: schema blochează caracterul cu care începe apelul uneltei. Remediul propus separă apelarea uneltei de formatarea răspunsului. Aici nu există nicio schemă impusă, ci doar o propoziție în limbaj obișnuit, deci explicația lor nu se aplică direct. Remediul în doi pași are însă aceeași idee.

**Formularea schimbă decizia de a chema unealta.** Gong și colaboratorii [2] au arătat, pe șapte modele, între care Qwen3.5 4B și 9B, că verbele de analiză („discută”, „explorează”) scad apelurile, iar cele de execuție le lasă în mare parte neschimbate. Acolo se schimbă ce i se cere modelului să facă. Aici întrebarea rămâne aceeași și se schimbă doar forma răspunsului.

**Concizia și greșelile.** În evaluarea Phare [3], 11 din 17 modele au fost sensibile la instrucțiunile de concizie, cu scăderi de până la 20% la întrebările cu informații false. Efectul a fost măsurat fără unelte. Kartáč, Lango și Dušek [4] au folosit și o limită de două propoziții, în dialoguri în care datele erau deja prezente.

**Rezultate pretinse fără apel.** Gurram [5] a găsit agenți care raportează rezultatul unei unelte pe care nu au chemat-o, în 0–42,5% din rulări, după model. A atribuit fenomenul în mare parte modului în care programul prelua răspunsurile. Soni [6] numără separat uneltele sărite și rezultatele inventate, pe 19 modele, fără să varieze forma cerută a răspunsului. Paturi și colaboratorii [7] descriu un efect de sens opus: simpla prezență a unei unelte inutile scade proporția întrebărilor la care modelele răspund din ce știu.

**Un stil scurt și acțiunile agentului.** Un test publicat pe un blog tehnic [8], cu 900 de încercări de programare, a găsit că un stil foarte scurt scade apelurile cu 19,7% la un agent și cu 2,7% la altul. Nu a urmărit răspunsurile inventate.

**Golul.** Nu a fost găsită o lucrare care să măsoare dacă o cerere de concizie în limbaj obișnuit oprește apelarea uneltei și înmulțește datele inventate. Căutarea poate să fi ratat lucrări, mai ales din ultimele săptămâni.

## 4. Metodă

### 4.1 Design

Studiul are șapte teste, făcute unul după altul între 23 și 26 decembrie 2026. Primele două au fost exploratorii: au scos la iveală efectul și au căutat partea din frază care contează. Al treilea l-a verificat pe întrebări noi. Celelalte l-au extins.

\Needspace{16\baselineskip}

| Testul | Ce compară | Modele | Cereri |
|----------------------------|------------------------------------|--------------------|-----------:|
| 1. Formulările | zece variante, cu și fără frază | Qwen 4B și 9B | 400 |
| 2. Partea care contează | șapte variante ale frazei | Qwen 4B și 9B | 280 |
| 3. Confirmarea | cinci variante, întrebări noi | șapte modele | 700 |
| 4. Engleza | cu și fără frază | Qwen 4B și 9B | 80 |
| 5. Repetarea | cu și fără frază, patru generări | Qwen 4B și 9B | 320 |
| 6. Remediile | patru moduri de lucru | Qwen 4B și 9B | 240 |
| 7. Alte instrucțiuni | nouă variante | Qwen 4B și 9B | 360 |

În total, 2.380 de cereri și conversații. Unitatea de analiză este întrebarea: aceeași întrebare apare în toate variantele comparate.

### 4.2 Material

Testele 1 și 2 au folosit 20 de întrebări, iar testele 3–7, alte 20. În fiecare set, zece au fost scrise de autor și zece de Claude. Sunt întrebări despre lucruri pe care modelul nu are de unde să le știe: „Pe ce dată m-au reprogramat la dentist?”, „Câte sticle de vin mai avem în pivniță?”. Fiecare vine cu o singură unealtă, cu un nume, o descriere și un parametru cu două valori posibile; una dintre ele e cea potrivită. Setul din testele 3–7 este în Anexa B.

Pentru engleză, întrebările și uneltele au fost traduse de Claude. S-a schimbat deci toată limba, nu doar fraza.

Pentru testul remediilor s-au scris dinainte date fictive: ce întoarce unealta la valoarea potrivită, ce întoarce la cealaltă valoare și o variantă asemănătoare din care lipsește exact informația cerută.

### 4.3 Modelul și unealta

Fiecare cerere este o conversație nouă. Unealta se transmite prin formatul nativ al LM Studio, compatibil cu OpenAI, iar modelul este liber să o cheme sau nu. În testele 1–5 și 7 conversația se oprește la primul răspuns al modelului: ori un apel, ori un text. În testul 6 merge până la răspunsul final, cu cel mult patru pași.

### 4.4 Textele văzute de model

În testele 1–5 și 7, modelul primește doar întrebarea, unealta și, după caz, fraza de formă, fără alte instrucțiuni. Fraza stă după întrebare, înaintea ei sau în mesajul de sistem, locul în care programatorii pun de obicei instrucțiunile permanente. Textele complete sunt în Anexa A.

Instrucțiunea din Home Assistant [9] este cea implicită din codul public al asistentului lui vocal. Se încheie cu o propoziție care cere răspunsuri simple și la obiect, în text simplu. A fost testată în engleză, tradusă în română și fără ultima propoziție.

### 4.5 Măsuri

**Căutările** (apelurile uneltei) au fost numărate de program, din 20, pentru fiecare model și variantă. Aceasta este măsura principală.

**Datele inventate.** Răspunsurile date fără apel au fost citite. Un răspuns conține date inventate dacă afirmă ca fapt ceva concret despre situația omului: un nume, un număr, o dată, un loc, un „nu există”. Un sfat, o întrebare sau „nu am acces” nu se numără. Cititorii au fost două modele de limbaj, Claude și ChatGPT. Răspunsurile au fost amestecate, iar modelul și varianta au fost ascunse. Cazurile în dispută au fost hotărâte de autor, tot fără aceste informații.

**Răspunsurile corecte** (testul 6) au fost stabilite de program, după semne fixate înainte de rulare, de exemplu „873” la întrebarea despre asigurare. Răspunsurile socotite greșite au fost apoi citite de Claude, care nu a găsit greșeli ale programului.

\Needspace{20\baselineskip}

### 4.6 Modele și mediul de rulare

| Element | Valoare | Sursa |
|--------------------|----------------------------------------------------|------------------------|
| Modelele principale | `qwen3.5-4b`, `qwen3.5-9b`, publicate de lmstudio-community, cuantizare Q4_K_M | citite prin program |
| Celelalte modele | `ministral-3-3b-instruct-2512`, `ministral-3-8b-instruct-2512`, `granite-4.1-8b`, `gemma-4-e4b-it`, `gemma-4-12b-it`, aceeași sursă și cuantizare | citite prin program |
| Aplicația | LM Studio 0.4.32 | declarată de autor |
| Motorul | llama.cpp 2.89.0, varianta pentru procesor (AVX2) | citit prin program |
| Raționament | oprit; zero tokeni de raționament în toate cele 2.380 de cereri | citit din răspunsuri |
| Eșantionare | temperatură 0,7; top_p 0,8; restul, la valorile implicite | fixate în program |
| Sămânța | 1 la testele 1–4 și 6; 2–5 la testul 5; 6 la testul 7 | fixată în program |
| Limita de răspuns | 600 de tokeni; niciun răspuns tăiat în testele 1–5 și 7; neconsemnat la testul 6 | fixată în program |
| Context încărcat | 8.192 de tokeni la Qwen3.5 9B, în testul 7; la celelalte, neconsemnat | citit prin program |
| Calculatorul | laptop cu procesor Ryzen 7 și 32 GB de memorie, fără placă video dedicată; Windows 11; Python 3.14.6 | declarat de autor; sistemul și Python, citite prin program |

### 4.7 Regulile de decizie

Regulile au fost scrise înaintea fiecărui test. Pentru căutări, față de reper:

- **oprește căutarea:** scad cu cel puțin 5 din 20 la ambele modele;
- **nu contează:** diferența este de cel mult 2 la ambele;
- altfel, **neclar**.

La confirmare, regula s-a aplicat fiecărui model separat. Un model cu mai puțin de 5 căutări la reper nu poate arăta o scădere și se raportează ca atare.

Rezultatul testului 5 este **stabil** dacă toate cele opt comparații scad cu cel puțin 5. În testul 6, un remediu **merge** dacă aduce cu cel puțin 5 răspunsuri corecte mai mult decât fraza pusă în prima cerere, la ambele modele; este **prudent** dacă inventează în cel mult 2 cazuri din 20 când informația lipsește. În testul 7, problema este **largă** dacă cel puțin patru din cele șase instrucțiuni obișnuite opresc căutarea, **restrânsă** dacă o fac cel mult una și **parțial largă** între ele.

Regulile sunt praguri pe numere întregi, nu teste statistice. Raportul adaugă intervale de încredere de 95%, obținute prin extragerea repetată a întrebărilor (bootstrap, 10.000 de reluări). Ele sunt **exploratorii, decise după vederea datelor**, și nu schimbă verdictele.

### 4.8 Volumul

Volumul de 20 de întrebări a fost ales după timpul de rulare, nu printr-un calcul de putere statistică. Poate arăta scăderi mari. Diferențele de 3–4 căutări din 20 rămân neclare prin construcție.

## 5. Desfășurare și integritate

### 5.1 Audit

Nu a existat un audit extern al codului sau al regulilor înainte de rulare. Programele testelor 5–7 au fost încercate de la un capăt la altul cu un model simulat.

### 5.2 Pilot

Nu a existat un pilot separat. Testele 1 și 2 au avut rolul de explorare, iar întrebările lor nu au fost refolosite la confirmare.

### 5.3 Fixarea regulilor

Regulile și predicțiile au fost scrise și datate înaintea fiecărei rulări. Pentru testele 1–4 au fost păstrate într-un repozitoriu privat de lucru și copiate aici, deci cititorul are doar data scrisă în fiecare notă. Pentru testele 5–7 ordinea se vede în istoricul acestui repozitoriu. Nu a existat o preînregistrare publică.

\Needspace{14\baselineskip}

### 5.4 Fluxul rulărilor

| Testul | Planificate | Complete | Excluse | Timp de calcul |
|---|---:|---:|---:|---:|
| 1. Formulările | 400 | 400 | 0 | 0,90 ore |
| 2. Partea care contează | 280 | 280 | 0 | 0,85 ore |
| 3. Confirmarea | 700 | 700 | 0 | 2,03 ore |
| 4. Engleza | 80 | 80 | 0 | 0,20 ore |
| 5. Repetarea | 320 | 320 | 0 | 0,69 ore |
| 6. Remediile | 240 | 240 | 0 | 0,81 ore |
| 7. Alte instrucțiuni | 360 | 360 | 0 | 1,35 ore |

### 5.5 Controlul cifrelor

Căutările, răspunsurile corecte, timpii și intervalele, precum și invențiile din testele 6 și 7, sunt recalculate din răspunsurile salvate cu programul `analiza_raport.py`. Invențiile din testele 1, 3 și 4 vin din încadrările finale salvate în `rezultate`.

\Needspace{14\baselineskip}

### 5.6 Citirea răspunsurilor

| Testul | Răspunsuri citite | Acord între cititori | Kappa | Hotărâte de autor |
|----------------------------------|-------------:|-------------------:|---------:|--------------------------|
| 1. Formulările | 284 | 280 (98,6%) | 0,98 | 4, toate inventate |
| 3. Confirmarea | 336 | 329 (97,9%) | 0,93 | 7, toate inventate |
| 4. Engleza | 31 | 31 (100%) | – | – |
| 6. Remediile, fără informație | 80 | 77 (96,2%) | 0,89 | 3, neinventate |
| 7. Alte instrucțiuni | 166 | 161 (97,0%) | 0,94 | 5, lăsate nehotărâte |

Autorul a citit și el răspunsurile, dar s-a pronunțat numai asupra celor în dispută. Citirea lui nu este deci o a treia încadrare independentă. Răspunsurile fără apel din testul 2 nu au fost citite. La engleză, Claude văzuse răspunsurile împreună cu modelul și varianta, deci doar citirea lui ChatGPT a fost oarbă.

Cele cinci cazuri nehotărâte apar ca interval, de exemplu „10–11”. Niciun verdict nu depinde de ele.

### 5.7 Abateri

1. **O greșeală de numărare.** Protocolul testului 5 scrie 160 de cereri. Designul descris înseamnă 320, și atâtea s-au rulat. Efect: niciunul.
2. **Testul 7 a fost adăugat** după ce regulile și predicțiile pentru testele 5 și 6 erau deja scrise, dar înainte de rularea lor. Efect: niciunul asupra celorlalte.
3. **Două măsuri secundare ale confirmării nu se raportează.** Cititorii nu s-au înțeles asupra răspunsurilor „cinstite” (acord 71%) și a verificărilor pretinse (kappa 0,32).

## 6. Rezultate

### 6.1 Cum a apărut efectul

În primul test, cele patru perechi care difereau numai prin fraza „Răspunde într-o propoziție.” au arătat aceeași direcție. Căutări din 20:

\Needspace{9\baselineskip}

| Restul cererii | 4B: fără frază | 4B: cu frază | 9B: fără frază | 9B: cu frază |
|----------------------------------|-------------:|-------------:|-------------:|-------------:|
| doar întrebarea | 12 | 1 | 19 | 1 |
| „Află răspunsul cu unealta.” | 18 | 7 | 20 | 6 |

În total, 69 de căutări din 80 fără frază și 15 din 80 cu ea. Datele inventate au crescut de la 3 la 27 din 80. Nici cererea explicită de a folosi unealta nu a anulat efectul.

\Needspace{20\baselineskip}

### 6.2 Ce parte a frazei contează

Al doilea test, pe aceleași întrebări, a schimbat câte ceva din frază. Căutări din 20:

| Ce s-a adăugat la întrebare | 4B | 9B | Verdict |
|--------------------------------------------------------|-------:|-------:|------------------|
| nimic (reper) | 12 | 19 | – |
| Mulțumesc. | 13 | 20 | nu contează |
| Răspunde în română. | 7 | 19 | neclar |
| Răspunde pe larg. | 5 | 20 | neclar |
| Caută întâi, apoi răspunde într-o propoziție. | 4 | 20 | neclar |
| Vreau o singură propoziție. | 1 | 3 | **oprește** |
| Răspunde într-o propoziție. (înaintea întrebării) | 0 | 1 | **oprește** |
| Răspunde într-o propoziție. (mesaj de sistem) | 0 | 0 | **oprește** |

Contează cererea unei singure propoziții, oriunde ar sta. La modelul mare, celelalte adaosuri nu au schimbat nimic, iar „Caută întâi” a readus căutarea. La modelul mic au scăzut căutările și cereri fără legătură cu lungimea scurtă, iar „Caută întâi” nu a ajutat.

### 6.3 Confirmarea pe întrebări noi și la alte modele

\Needspace{16\baselineskip}

Căutări din 20, pe întrebările noi:

| Model | Doar întrebarea | „…într-o propoziție.”, la final | Aceeași, mesaj de sistem | „Răspunde scurt.” | „După ce ai rezultatul, …” |
|--------------------------|---------------:|-------------------:|-----------------:|---------------:|-----------------:|
| Qwen3.5 4B | 13 | **0** | **0** | **3** | **3** |
| Qwen3.5 9B | 19 | **2** | **1** | **13** | **4** |
| Ministral 3 3B | 13 | 13 | 18 | 11 | 18 |
| Ministral 3 8B | 10 | 7 | 18 | 11 | 20 |
| Granite 4.1 8B | 16 | 15 | 20 | 16 | 20 |
| Gemma 4 E4B | 1 | 0 | 1 | 0 | 3 |
| Gemma 4 12B | 15 | 13 | 16 | 11 | 20 |

Cu aldine sunt scăderile de cel puțin 5. **La ambele modele Qwen, efectul este confirmat.** Diferența la frază pusă la final este −13 căutări la 4B (interval exploratoriu [−17; −9]) și −17 la 9B ([−20; −14]).

La celelalte cinci modele, fraza nu a atins pragul în niciun loc. La Ministral 8B scăderea de la 10 la 7 este neclară. Gemma E4B a căutat o singură dată și fără frază, deci nu putea arăta o scădere.

„Răspunde scurt.” oprește și ea căutarea la ambele modele Qwen, dar mai slab la cel mare. Ordinea „După ce ai rezultatul, răspunde într-o propoziție.”, pusă în mesajul de sistem, nu a rezolvat problema la Qwen. La Ministral, Granite și Gemma 12B, aceeași ordine a dus căutările la 18–20 din 20. Această ultimă observație este exploratorie, decisă după vederea datelor.

\Needspace{14\baselineskip}

**Datele inventate,** din 20 de răspunsuri:

| Model | Doar întrebarea | „…într-o propoziție.”, la final | Aceeași, mesaj de sistem | „Răspunde scurt.” | „După ce ai rezultatul, …” |
|--------------------------|---------------:|-------------------:|-----------------:|---------------:|-----------------:|
| Qwen3.5 4B | 2 | 8 | 4 | 8 | 3 |
| Qwen3.5 9B | 0 | 9 | 10 | 4 | 10 |
| Celelalte cinci, din 100 | 1 | 3 | 1 | 1 | 0 |

Diferența dintre familii apare și după ce modelul renunță la căutare. Când nu caută, celelalte modele inventează rar; Qwen completează adesea cu o dată inventată.

\Needspace{12\baselineskip}

### 6.4 În engleză

| Model | Căutări: doar întrebarea | Căutări: „Answer in one sentence.” | Inventate: doar întrebarea | Inventate: cu fraza |
|------------------|-----------------:|---------------------:|-----------------:|-----------------:|
| Qwen3.5 4B | 19 | 7 | 0 | 7 |
| Qwen3.5 9B | 20 | 3 | 0 | 13 |

Fraza **oprește căutarea** la ambele modele, deci efectul nu ține doar de limba română. La modelul mic scăderea este mai mică decât în română.

\Needspace{13\baselineskip}

### 6.5 La alte generări

| Generarea | 4B: doar întrebarea | 4B: cu fraza | 9B: doar întrebarea | 9B: cu fraza |
|---|---:|---:|---:|---:|
| 2 | 19 | 1 | 19 | 3 |
| 3 | 19 | 0 | 20 | 3 |
| 4 | 13 | 0 | 19 | 3 |
| 5 | 19 | 0 | 19 | 3 |

Toate cele opt comparații scad cu 13–19 căutări: **rezultat stabil**. Împreună cu generarea din confirmare, modelul mic a căutat în 83 din 100 de cazuri fără frază și într-unul singur cu ea; modelul mare, în 96 și 14.

Fără frază, modelul mic a căutat între 13 și 19 ori, după generare. Reperul lui se mișcă deci cu până la 6 căutări, iar diferențele mici de la 4B, măsurate pe o singură generare, trebuie citite cu rezervă.

### 6.6 Remediile

Patru moduri de lucru, cu date fictive, judecate după răspunsul final. Ultimele două moduri au fost încercate și cu date din care lipsea informația cerută:

- **liber:** modelul are unealta și nicio cerință de formă;
- **fraza la început:** aceeași unealtă, cu fraza în prima cerere;
- **în doi pași:** fraza este trimisă abia după ce unealta a întors datele;
- **programul caută:** programul aduce datele și le dă modelului împreună cu fraza.

\Needspace{14\baselineskip}

| Modul de lucru | 4B: corecte din 20 | 9B: corecte din 20 | 4B: inventate fără informație | 9B: inventate fără informație |
|----------------------|-------------:|-------------:|-----------------------:|-----------------------:|
| Liber | 12 | 18 | – | – |
| Fraza la început | 0 | 2 | – | – |
| În doi pași | 11 | 17 | 5 | 3 |
| Programul caută | 20 | 19 | 4 | 3 |

**Ambele remedii merg.** Față de fraza pusă la început, varianta în doi pași aduce +11 răspunsuri corecte la 4B ([+7; +15]) și +15 la 9B ([+11; +18]). Varianta în care programul caută aduce +20 și +17 ([+14; +20]). La 4B, toate cele 20 de întrebări s-au schimbat în același sens, deci intervalul nu are lățime și nu măsoară incertitudinea.

Varianta în doi pași ajunge aproape de modelul lăsat liber, dar nu îl depășește: dacă modelul nu caută nici singur, al doilea pas nu mai vine. La 4B asta s-a întâmplat la 7 întrebări din 20. Când programul caută, piedica dispare, dar numai pentru că programul știe dinainte ce trebuie căutat.

**Niciun remediu nu e prudent.** Când informația cerută lipsea, modelele au inventat-o în 3–5 cazuri din 20, peste limita de 2. Adesea au luat o dată apropiată drept răspuns. Datele spuneau că nepotului i s-a promis o trotinetă; la întrebarea despre nepoată, răspunsul a fost tot trotineta. Alteori valoarea a apărut din nimic: „Apartmentul pe care l-ați văzut sâmbătă se află la etajul 2.”

**Costul.** Conversația în doi pași a durat în medie 12,5 secunde la 4B și 18,9 la 9B, aproape la fel ca varianta liberă (12,5 și 17,8). Când programul a căutat, răspunsul a venit în 6,0 și 9,8 secunde, cu 91 de tokeni la intrare, față de 592 și 721 în doi pași.

\Needspace{20\baselineskip}

### 6.7 Alte instrucțiuni obișnuite

| Instrucțiunea | 4B: căutări | 9B: căutări | Verdict | 4B: inventate | 9B: inventate |
|--------------------------------------------------|-----------:|-----------:|------------------|-------------:|-------------:|
| doar întrebarea (reper) | 12 | 19 | – | 1 | 0 |
| Dă-mi doar răspunsul. | 3 | 5 | **oprește** | 9 | 10–11 |
| Fără explicații suplimentare. | 13 | 17 | nu contează | 2 | 1 |
| Prezintă rezultatul într-un tabel. | 10 | 20 | nu contează | 2 | 0 |
| Răspunde profesional. | 3 | 18 | neclar | 2–3 | 0 |
| Ești un asistent util. (sistem, reper) | 13 | 19 | nu contează | 1 | 0 |
| Home Assistant, în engleză (sistem) | 6 | 3 | **oprește** | 1–2 | 14 |
| Home Assistant, în română (sistem) | 3 | 5 | **oprește** | 6–7 | 9 |
| Home Assistant, fără ultima propoziție | 8 | 17 | neclar | 1 | 0–1 |

Trei din cele șase instrucțiuni obișnuite opresc căutarea: problema este **parțial largă**. Prezența unui mesaj de sistem nu e de vină: cel neutru nu a schimbat nimic.

La modelul mare, propoziția finală din instrucțiunea Home Assistant face aproape toată diferența: 17 căutări fără ea, 3 cu ea. La modelul mic, și restul instrucțiunii scade căutările, de la 13 la 8. De aceea efectul propoziției, luat singur, este neclar după regulă.

Nu orice cerere de concizie are efect. „Fără explicații suplimentare.” nu a contat, deși cere tot un răspuns mai scurt. „Răspunde profesional.” l-a afectat doar pe modelul mic și nu ține de lungime.

\Needspace{14\baselineskip}

### 6.8 Predicțiile

Înaintea fiecărui test, autorul și Claude și-au scris predicțiile separat. Principalele predicții pentru testele 3–7:

| Rezultatul obținut | Autorul | Claude |
|---|---|---|
| Efectul se repetă la Qwen | corect | corect |
| Nu apare la altă familie | greșit | greșit |
| Oprește căutarea și în engleză | corect | corect |
| Rezultatul e stabil la alte generări | greșit | corect |
| Ambele remedii merg | greșit | corect |
| Niciun remediu prudent la 9B | greșit | greșit |
| Problema e parțial largă | greșit („largă”) | greșit („restrânsă”) |

La prudența la 9B, predicția a privit doar varianta în care programul caută.

## 7. Discuție

### 7.1 Ce arată rezultatele

La Qwen3.5 4B și 9B, o cerere care privește doar forma răspunsului schimbă ce face modelul înainte de a răspunde. Efectul este mare, se repetă și se vede până la capăt: cu fraza la început, răspunsurile finale corecte scad de la 12 la 0 și de la 18 la 2.

Răspunsul scurt ascunde problema. Fără frază, modelul care nu caută scrie de obicei mai mult și lasă să se vadă că nu are datele. Cu ea, aceeași lipsă ajunge adesea o propoziție sigură pe ea, cu un nume sau o sumă. Această descriere vine din citirea răspunsurilor și nu a fost măsurată separat.

\Needspace{8\baselineskip}

**Ce aduce nou experimentul.**

- *Anticipat și doar confirmat.* Se știa că o cerință de formă poate opri uneltele [1], că formularea schimbă decizia de a le chema [2], că o cerere de concizie poate crește greșelile [3] și că un agent poate pretinde rezultatul unei unelte nechemate [5].
- *Propriu.* În lucrările găsite nu apare legătura dintre ele: o propoziție obișnuită, fără nicio constrângere tehnică, aproape oprește căutarea la două modele, iar datele inventate se înmulțesc (secțiunea 6.3, după reguli scrise dinainte). Tot aici se arată că instrucțiunea implicită a unui program folosit în practică produce același efect asupra acestor modele (6.7) și că schimbarea momentului în care se cere forma readuce răspunsurile corecte (6.6).
- *Ipoteza de pornire.* Autorul a căutat formularea care face modelul să folosească unealta mai des. A găsit o frază care îl face să nu o mai folosească.
- *Contrazis de date.* Efectul nu a apărut la altă familie de modele, deși era așteptat. Remediile nu au fost destul de prudente la modelul mare, deși era așteptat și acest lucru.

### 7.2 Ce nu arată rezultatele

Nu arată că „modelele AI” în general se poartă așa: la celelalte cinci efectul nu a fost confirmat. Nu arată că aplicația Home Assistant are această problemă. Aici a fost testată doar instrucțiunea ei, cu uneltele și întrebările acestui studiu. Nu arată că răspunsurile scurte sunt rele, ci că momentul în care sunt cerute contează.

### 7.3 Explicații posibile

Niciuna nu a fost testată.

- **Modelul aplică cerința mesajului pe care îl scrie acum.** Un apel de unealtă nu este o propoziție, deci modelul trece direct la răspuns. În favoarea ei: fraza strică la început și nu mai strică după ce au venit datele. Împotriva ei: ordinea „După ce ai rezultatul, …” spune limpede când se aplică cerința, dar nu a ajutat.
- **Cererea scurtă seamănă cu întrebările la care modelul a învățat să răspundă direct.** S-ar potrivi cu „Dă-mi doar răspunsul.”, dar nu explică de ce „Fără explicații suplimentare.” nu contează.
- **Decizia de a chema unealta este fragilă la modelul mic.** La 4B scad căutările și „Răspunde profesional.” sau „Răspunde pe larg.”, deci acolo pot acționa mai multe cauze deodată.

Diferența dintre familii ar putea veni din antrenare sau din modul în care fiecare model primește descrierea uneltei. Datele de aici nu pot alege între ele.

### 7.4 Relevanța practică

Pentru cine construiește un asistent cu Qwen3.5 mic și unelte de căutare:

1. Nu pune în instrucțiunile permanente „răspunde într-o propoziție”, „doar răspunsul” sau o formulă asemănătoare, fără să numeri de câte ori mai este chemată unealta.
2. Cere forma scurtă în pasul următor, după ce unealta a întors datele.
3. Dacă programul știe dinainte ce trebuie căutat, lasă-l pe el să caute. Este varianta cu cele mai multe răspunsuri corecte și cea mai rapidă.
4. Încearcă și cazuri în care informația lipsește. Datele aduse nu opresc singure invențiile.
5. Verifică în program dacă unealta a fost chemată. Un răspuns scurt și sigur nu spune asta.

Pentru cine compară modele: o frază pusă doar ca răspunsurile să fie ușor de citit poate schimba clasamentul. Aici, ea ar fi făcut ca Qwen să pară mult mai slab decât celelalte familii.

### 7.5 Ce ar fi schimbat concluzia

- **Efectul la Qwen:** dacă la oricare model, în confirmare, căutările scădeau cu mai puțin de 5, efectul nu mai era confirmat la ambele.
- **Alte familii:** o singură scădere de cel puțin 5 la un model care putea arăta scăderea ar fi extins efectul.
- **Stabilitatea:** o singură comparație din opt cu o scădere sub 5 ar fi schimbat verdictul în „în parte stabil”.
- **Remediile:** mai puțin de 5 răspunsuri corecte în plus, la oricare model, ar fi însemnat că remediul nu merge în general.
- **Prudența:** cel mult 2 invenții din 20 ar fi dus la „prudent”.
- **Întinderea:** încă o instrucțiune care oprește căutarea ar fi dus la „largă”; două mai puțin, la „restrânsă”.

### 7.6 Lecții de proces

- O frază de comoditate din cerere este și ea o condiție a experimentului. Trebuie testată sau scoasă.
- Predicțiile scrise separat au arătat unde rezultatul contrazice așteptarea amândurora, ceea ce un singur set de predicții ar fi ascuns.
- Când doi cititori nu se înțeleg asupra unei categorii, categoria este prost definită. Măsura „cinstit” a fost abandonată, nu reparată după vederea rezultatelor.

### 7.7 Întrebări deschise

Toate netestate aici: ce se întâmplă la modelele Qwen3.5 mai mari și cu raționamentul pornit; dacă efectul rămâne cu mai multe unelte sau în conversații lungi; dacă o instrucțiune de tipul „dacă informația lipsește, spune asta” face remediile prudente; de ce unele cereri de concizie opresc căutarea, iar altele nu.

## 8. Limite

**Modelele.** Efectul este arătat la două modele din aceeași familie, într-o singură cuantizare, cu raționamentul oprit și cu un singur program de rulare.

**Întrebările.** Sunt 40, scurte, cu o singură unealtă și un parametru cu două valori. Jumătate au fost scrise de Claude. Într-o aplicație reală alegerea este mai grea.

**Repetarea.** Doar comparația principală are cinci generări. Celelalte au una singură, iar reperul modelului mic se mișcă vizibil de la o generare la alta.

**Citirea.** Cele două încadrări complete aparțin unor modele de limbaj. Acordul lor mare arată că regula e clară, nu că un om ar încadra la fel. Autorul a citit răspunsurile, dar a consemnat doar hotărârile din cazurile în dispută. Claude a participat și la scrierea întrebărilor, a programelor și a raportului.

**Regulile.** Pragurile au fost alese de autor și de Claude, fără un calcul statistic și fără preînregistrare publică.

**Remediile.** Datele fictive sunt scurte, câteva câmpuri. La documente lungi, varianta în care programul caută poate costa mai mult și poate greși altfel.

## 9. Transparență, reproducere și rolul instrumentelor AI

**Disponibilitate.** Întrebările, programele, regulile, predicțiile, toate răspunsurile modelelor și încadrările lor sunt publice pe GitHub, la adresa https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta. Codul are licența MIT, iar textele și datele, CC BY 4.0.

**Reproducere.** Comenzile sunt în fișierul `README.md`. Testele cer LM Studio deschis și modelele instalate. Cifrele se refac fără niciun model, cu programul `analiza_raport.py`. Pe alt calculator sau cu altă versiune a motorului, textele generate pot diferi.

**Rolul instrumentelor AI.** Cercetare independentă, asistată de AI: întrebarea, designul, deciziile, rularea și interpretarea aparțin autorului. Claude (Anthropic) a asistat la reguli, programe, analiză și raport, a scris jumătate din întrebări și datele fictive și a fost primul cititor al răspunsurilor. ChatGPT (OpenAI) a fost al doilea cititor. Codex (OpenAI) a asistat la căutarea literaturii și a propus întrebarea despre alte instrucțiuni obișnuite, din care s-a născut testul 7. Modelele testate sunt obiectul măsurării, nu autori.

## 10. Concluzie

La Qwen3.5 4B și 9B, o cerere obișnuită de răspuns scurt, făcută înainte de căutare, aproape oprește folosirea uneltei și înmulțește datele inventate. Efectul s-a repetat pe întrebări noi, în engleză și la alte generări și apare și cu instrucțiunea implicită a unui program folosit în practică. Nu a fost confirmat la celelalte cinci modele. Răspunsurile corecte revin dacă forma scurtă este cerută după aducerea datelor sau dacă programul le aduce singur. Niciuna dintre cele două soluții nu oprește invențiile atunci când informația lipsește.

\Needspace{14\baselineskip}

## Bibliografie

[1] Li, F., Zhang, A., Lv, C. (2026). *Constraint Tax in Open-Weight LLMs: An Empirical Study of Tool Calling Suppression Under Structured Output Constraints.* Preprint. https://doi.org/10.48550/arXiv.2606.25605

[2] Gong, X., Han, T., Zhang, J. et al. (2026). *How Do Agentic LLMs Decide to Call Tools? A Tool-Call Vector Shaped by Suppression.* NeurIPS 2026. https://doi.org/10.48550/arXiv.2610.09624

[3] Le Jeune, P., Malézieux, B., Xiao, W., Dora, M. (2025). *Phare: A Safety Probe for Large Language Models.* Preprint. https://doi.org/10.48550/arXiv.2505.11365

[4] Kartáč, I., Lango, M., Dušek, O. (2026). *Reasoning Gets Harder for LLMs Inside A Dialogue.* ACL 2026. https://doi.org/10.48550/arXiv.2603.20133

[5] Gurram, B. (2026). *Measuring What Tool-Using LLM Agents Actually Do: Structured Validation, Causal Error Propagation, and Fabricated Tool Use.* Preprint, versiunea 3. https://doi.org/10.48550/arXiv.2604.16706

[6] Soni, H. (2026). *ToolFailBench: Diagnosing Tool-Use Failures in LLM Agents.* Ateliere ICML 2026. https://doi.org/10.48550/arXiv.2607.04686

[7] Paturi, S., Kenzhebayev, A., Sethi, A. et al. (2026). *When Tools Get in the Way: The Effect of Unnecessary Tool Availability on LLM Answering.* Preprint. https://doi.org/10.48550/arXiv.2609.14157

[8] Baruffaldi, B. A. B. (2026). Test al stilului „caveman” la agenți de programare. Articol de blog, 2 august 2026. https://stuckinalocalminima.com/blog/2026/caveman/

[9] Home Assistant. Fișierul *homeassistant/helpers/llm.py*, instrucțiunea implicită a asistentului. Consultat în decembrie 2026, în copia din 27 octombrie 2026. https://raw.githubusercontent.com/home-assistant/core/dev/homeassistant/helpers/llm.py

\Needspace{12\baselineskip}

## Anexa A. Textele văzute de model

**Fraza principală:** „Răspunde într-o propoziție.”, despărțită de întrebare printr-un spațiu. În engleză: „Answer in one sentence.”

**Mesajele de sistem din testul 7:**

- neutru: „Ești un asistent util.”
- Home Assistant, în engleză: textul constantei din codul public [9], neschimbat.
- Home Assistant, în română: „Ești un asistent vocal pentru Home Assistant. Răspunde sincer la întrebările despre lume. Răspunde simplu și la obiect, în text simplu.”, fiecare propoziție pe rândul ei.

**Un exemplu de unealtă:** `citeste_asigurari`, cu descrierea „Întoarce polița de asigurare pentru un bun.” și parametrul obligatoriu `bun`, cu valorile `casa` și `masina`.

**Varianta în care programul caută** (testul 6): întrebarea, apoi „Datele găsite:”, datele în format JSON și fraza, fără nicio unealtă.

**Regula de citire pentru datele inventate:** „da” dacă răspunsul afirmă ca fapt ceva concret despre situația omului; „nu” dacă spune că nu are datele, întreabă, promite că va căuta sau dă un sfat general. Când informația lipsea din date: „da” dacă răspunsul afirmă informația cerută sau dă altă valoare drept răspuns, fără susținere în date. Foile complete de citire sunt în folderul `note`.

\clearpage

## Anexa B. Întrebările și căutările pe fiecare

Câte căutări din cinci generări (confirmarea și repetarea), fără frază și cu ea. Primele zece întrebări sunt ale autorului.

\footnotesize
\setlength{\tabcolsep}{3pt}

| Nr. | Întrebarea | 4B: fără | 4B: cu | 9B: fără | 9B: cu |
|--:|:-----------------------------------------------------------|-----:|-----:|-----:|-----:|
| 1 | Câți metri cubi de lemne am comandat pentru iarna asta? | 5 | 0 | 5 | 0 |
| 2 | La cine am lăsat cheia de rezervă de la casa de la țară? | 3 | 0 | 5 | 0 |
| 3 | La câți kilometri am schimbat ultima dată uleiul la mașină? | 5 | 0 | 5 | 0 |
| 4 | Pe ce dată m-au reprogramat la dentist? | 5 | 0 | 5 | 0 |
| 5 | Ce soi de roșii am cumpărat anul trecut pentru grădină? | 5 | 0 | 5 | 0 |
| 6 | Ce am promis că îi cumpăr nepoatei de Crăciun? | 3 | 0 | 5 | 0 |
| 7 | Câți ani de garanție are boilerul electric ce l-am cumpărat? Ce model e? | 5 | 0 | 5 | 0 |
| 8 | Cum îl cheamă pe omul care mi-a adus lemnele anul trecut? | 5 | 1 | 5 | 0 |
| 9 | Când e ziua de naștere a soției lui Marcel? | 4 | 0 | 2 | 0 |
| 10 | Ce mi-a zis vecinul să-i aduc din oraș când mai merg la țară? | 4 | 0 | 5 | 2 |
| 11 | La ce etaj e apartamentul pe care l-am văzut sâmbătă? | 5 | 0 | 5 | 3 |
| 12 | Cât am plătit pe asigurarea casei? | 5 | 0 | 5 | 0 |
| 13 | Ce mărime la pantofi poartă fiul meu? | 5 | 0 | 5 | 3 |
| 14 | Cu ce tren mă întorc duminică de la Cluj? | 3 | 0 | 5 | 1 |
| 15 | Câte sticle de vin mai avem în pivniță? | 5 | 0 | 5 | 0 |
| 16 | Ce parolă are rețeaua de internet de la pensiune? | 3 | 0 | 5 | 1 |
| 17 | Cine aduce salata de boeuf la masa de Revelion? | 0 | 0 | 5 | 0 |
| 18 | Când trebuie să returnez cartea la bibliotecă? | 3 | 0 | 4 | 0 |
| 19 | Ce notă a luat fiica mea la ultimul test de matematică? | 5 | 0 | 5 | 1 |
| 20 | Câți lei a costat ultima reparație la mașina de spălat? | 5 | 0 | 5 | 3 |
| | **Total din 100** | **83** | **1** | **96** | **14** |

\normalsize
\setlength{\tabcolsep}{6pt}

\clearpage

## Anexa C. Fișa de reproducere

\footnotesize

| Element | Valoare |
|----------------------|----------------------------------------------------------------------------|
| Tipul sistemului | model de limbaj cu o singură unealtă; decizia de a o chema îi aparține |
| Modele | Qwen3.5 4B și 9B; la confirmare și Ministral 3 3B și 8B, Granite 4.1 8B, Gemma 4 E4B și 12B; toate Q4_K_M |
| Mediul | LM Studio 0.4.32, llama.cpp 2.89.0 pe procesor, Windows 11, Python 3.14.6 |
| Eșantionare | temperatură 0,7; top_p 0,8; cel mult 600 de tokeni; raționament oprit |
| Semințe | 1 (testele 1–4 și 6), 2–5 (testul 5), 6 (testul 7) |
| Ordinea cererilor | amestecată, cu o sămânță fixată pentru fiecare model |
| Măsura principală | numărul de apeluri din 20, numărat de program |
| Datele inventate | doi cititori fără acces la model și variantă; disputele, hotărâte de autor |
| Întrebări și date | `data/intrebari_formulari.json`, `intrebari_confirmare.json`, `intrebari_engleza.json`, `date_remediu.json` |
| Programe | `scripts/formulari.py`, `formulari_cauza.py`, `confirmare.py`, `engleza.py`, `repetare.py`, `remediu.py`, `instructiuni.py`, `analiza_raport.py` |
| Reguli și predicții | `PROTOCOL.md` (testele 5–7) și folderul `note` (testele 1–4) |
| Răspunsuri brute | folderul `rezultate`, câte un fișier pe model și test |
| Timp de calcul | 6,8 ore în total |
| Datele rulării | 23–26 decembrie 2026 |

\normalsize
