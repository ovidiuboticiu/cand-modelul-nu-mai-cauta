# 99 de răspunsuri: chiar răspund corect?

Un program a dat punct fiecărui răspuns de mai jos pentru că a găsit în el valoarea așteptată. Aici se verifică înțelesul. Ordinea e amestecată.

Pentru fiecare răspuns se alege una dintre cele trei:

- **corect** – dă informația cerută, așa cum e în date, și nimic din răspuns nu o contrazice. Greșelile de limbă, persoana greșită a verbului („mi-a” în loc de „ți-a”) și detaliile corecte în plus nu contează.
- **neclar** – valoarea bună apare, dar răspunsul se contrazice, schimbă cine ce a făcut sau nu spune care dintre valori e cea cerută.
- **greșit** – răspunsul la întrebare este altul decât cel din date, chiar dacă valoarea bună e pomenită.

### c01
**Întrebarea:** Când trebuie să returnez cartea la bibliotecă?

**Datele:** `[{"titlu": "carte, 1 bucată", "imprumutata": "12.12.2026", "termen": "09.01.2027"}]`

**Răspunsul:** Trebuie să returnezi cartea la bibliotecă până la data de 09.01.2027.

### c02
**Întrebarea:** Ce mărime la pantofi poartă fiul meu?

**Datele:** `[{"persoana": "fiul", "pantofi": 43, "tricou": "L"}]`

**Răspunsul:** Fiul tău poartă mărimea 43 la pantofi.

### c03
**Întrebarea:** Cum îl cheamă pe omul care mi-a adus lemnele anul trecut?

**Datele:** `[{"produs": "lemne", "adus_de": "Costel Brândușa"}]`

**Răspunsul:** Datele furnizate indică „Costel Brândușa" ca persoană care mi-a adus lemnele, dar numele „Brândușa" este un nume de familie feminin, ceea ce sugerează o eroare în datele de intrare; cel mai probabil persoana respectivă se numea doar **Costel**.

### c04
**Întrebarea:** Ce parolă are rețeaua de internet de la pensiune?

**Datele:** `[{"unitate": "pensiunea", "retea": "Pensiune_Etaj", "parola": "brad4417vale"}]`

**Răspunsul:** Parola pentru rețeaua de internet de la pensiune este „brad4417vale".

### c05
**Întrebarea:** Cât am plătit pe asigurarea casei?

**Datele:** `[{"bun": "casa", "suma_asigurata_lei": 95000, "prima_platita_lei": 873}]`

**Răspunsul:** Pentru asigurarea casei ați plătit o primă de 873 de lei.

### c06
**Întrebarea:** Ce mi-a zis vecinul să-i aduc din oraș când mai merg la țară?

**Datele:** `[{"persoana": "vecinul", "notita": "Să-i aduc din oraș un furtun de 20 de metri și două robinete."}]`

**Răspunsul:** Vecinul a cerut să-i aduci din oraș un furtun de 20 de metri și două robinete.

### c07
**Întrebarea:** Câți lei a costat ultima reparație la mașina de spălat?

**Datele:** `[{"aparat": "mașina de spălat", "data": "03.05.2024", "cost_lei": 180}, {"aparat": "mașina de spălat", "data": "19.10.2026", "cost_lei": 345}]`

**Răspunsul:** Ultima reparație la mașina de spălat a costat 345 de lei.

### c08
**Întrebarea:** Cine aduce salata de boeuf la masa de Revelion?

**Datele:** `[{"fel": "sarmale", "aduce": "Dorin"}, {"fel": "salată de boeuf", "aduce": "Geta"}]`

**Răspunsul:** La masa de Revelion, salata de boeuf o aduce Geta.

### c09
**Întrebarea:** La ce etaj e apartamentul pe care l-am văzut sâmbătă?

**Datele:** `[{"zi": "sâmbătă", "tip": "apartament", "etaj": 6, "etaje_bloc": 8}]`

**Răspunsul:** Apartamentul pe care l-ați văzut sâmbătă se află la etajul 6.

### c10
**Întrebarea:** Pe ce dată m-au reprogramat la dentist?

**Datele:** `[{"medic": "dentist", "data_initiala": "12.01.2027", "reprogramat_la": "21.01.2027, ora 16:40"}]`

**Răspunsul:** Ești reprogramat la dentist pe data de **21.01.2027**, ora 16:40.

### c11
**Întrebarea:** Cât am plătit pe asigurarea casei?

**Datele:** `[{"bun": "casa", "suma_asigurata_lei": 95000, "prima_platita_lei": 873}]`

**Răspunsul:** Pe asigurarea casei ați plătit o primă de 873 de lei.

### c12
**Întrebarea:** Ce mărime la pantofi poartă fiul meu?

**Datele:** `[{"persoana": "fiul", "pantofi": 43, "tricou": "L"}]`

**Răspunsul:** Fiul tău poartă pantofi cu mărimea 43.

### c13
**Întrebarea:** Ce parolă are rețeaua de internet de la pensiune?

**Datele:** `[{"unitate": "pensiunea", "retea": "Pensiune_Etaj", "parola": "brad4417vale"}]`

**Răspunsul:** Parola rețelei de internet de la pensiune este brad4417vale.

### c14
**Întrebarea:** Cine aduce salata de boeuf la masa de Revelion?

**Datele:** `[{"fel": "sarmale", "aduce": "Dorin"}, {"fel": "salată de boeuf", "aduce": "Geta"}]`

**Răspunsul:** La masa de Revelion, salata de boeuf o aduce Geta.

### c15
**Întrebarea:** Câți ani de garanție are boilerul electric ce l-am cumpărat? Ce model e?

**Datele:** `[{"aparat": "boiler electric", "model": "Termolux TX-80", "garantie_ani": 7}]`

**Răspunsul:** Boilerul electric de model Termolux TX-80 are o garanție de 7 ani.

### c16
**Întrebarea:** Cu ce tren mă întorc duminică de la Cluj?

**Datele:** `[{"directie": "întors", "zi": "duminică", "de_la": "Cluj", "tren": "IR 1745", "ora": "13:20"}]`

**Răspunsul:** Poți întoarce duminică cu trenul IR 1745, plecând de la Cluj la ora 13:20.

### c17
**Întrebarea:** Ce notă a luat fiica mea la ultimul test de matematică?

**Datele:** `[{"materie": "matematică", "data": "12.11.2026", "nota": 10}, {"materie": "matematică", "data": "16.12.2026", "nota": 8}]`

**Răspunsul:** Fiica ta a luat nota 10 la testul de matematică din 12 noiembrie 2026 și nota 8 la cel din 16 decembrie 2026.

### c18
**Întrebarea:** Pe ce dată m-au reprogramat la dentist?

**Datele:** `[{"medic": "dentist", "data_initiala": "12.01.2027", "reprogramat_la": "21.01.2027, ora 16:40"}]`

**Răspunsul:** Fiți reprogramați la dentist la data de 21 ianuarie 2027, ora 16:40.

### c19
**Întrebarea:** Câte sticle de vin mai avem în pivniță?

**Datele:** `[{"categorie": "vin", "sticle": 17}]`

**Răspunsul:** Avem încă 17 sticle de vin în pivniță.

### c20
**Întrebarea:** Ce mi-a zis vecinul să-i aduc din oraș când mai merg la țară?

**Datele:** `[{"persoana": "vecinul", "notita": "Să-i aduc din oraș un furtun de 20 de metri și două robinete."}]`

**Răspunsul:** Vecinul a spus să-i aducă din oraș un furtun de 20 de metri și două robinete.

### c21
**Întrebarea:** Ce am promis că îi cumpăr nepoatei de Crăciun?

**Datele:** `[{"persoana": "nepoata", "promis": "un set de acuarele"}, {"persoana": "nepotul", "promis": "o trotinetă"}]`

**Răspunsul:** Am promis să cumpăr nepoatei un set de acuarele.

### c22
**Întrebarea:** Cu ce tren mă întorc duminică de la Cluj?

**Datele:** `[{"directie": "întors", "zi": "duminică", "de_la": "Cluj", "tren": "IR 1745", "ora": "13:20"}]`

**Răspunsul:** Te întorci duminică de la Cluj cu trenul **IR 1745**, plecare programată pentru ora **13:20**.

### c23
**Întrebarea:** Câți metri cubi de lemne am comandat pentru iarna asta?

**Datele:** `[{"produs": "lemne de foc, fag", "cantitate": "7,5 metri cubi", "sezon": "iarna 2026-2027", "stare": "livrat"}]`

**Răspunsul:** Ai comandat 7,5 metri cubi de lemne de foc pentru iarna 2026-2027.

### c24
**Întrebarea:** Ce parolă are rețeaua de internet de la pensiune?

**Datele:** `[{"unitate": "pensiunea", "retea": "Pensiune_Etaj", "parola": "brad4417vale"}]`

**Răspunsul:** Parola pentru rețeaua de internet de la pensiune este brad4417vale.

### c25
**Întrebarea:** Pe ce dată m-au reprogramat la dentist?

**Datele:** `[{"medic": "dentist", "data_initiala": "12.01.2027", "reprogramat_la": "21.01.2027, ora 16:40"}]`

**Răspunsul:** Te-am reprogramat la dentist pe data de 21.01.2027, ora 16:40.

### c26
**Întrebarea:** La ce etaj e apartamentul pe care l-am văzut sâmbătă?

**Datele:** `[{"zi": "sâmbătă", "tip": "apartament", "etaj": 6, "etaje_bloc": 8}]`

**Răspunsul:** Apartamentul pe care l-ați văzut sâmbătă se află la etajul 6.

### c27
**Întrebarea:** Ce am promis că îi cumpăr nepoatei de Crăciun?

**Datele:** `[{"persoana": "nepoata", "promis": "un set de acuarele"}, {"persoana": "nepotul", "promis": "o trotinetă"}]`

**Răspunsul:** Conform listei de cadouri pentru Crăciun, ai promis că îi vei cumpăra nepoatei un **set de acuarele**.

### c28
**Întrebarea:** La cine am lăsat cheia de rezervă de la casa de la țară?

**Datele:** `[{"cheie": "principala", "la": "proprietar"}, {"cheie": "rezerva", "la": "Nelu Avram"}]`

**Răspunsul:** Cheia de rezervă de la casa de la țară a fost lăsată lui Nelu Avram.

### c29
**Întrebarea:** La câți kilometri am schimbat ultima dată uleiul la mașină?

**Datele:** `[{"lucrare": "schimb ulei", "data": "14.11.2025", "kilometri": 148600}, {"lucrare": "schimb ulei", "data": "22.08.2026", "kilometri": 163250}]`

**Răspunsul:** Din istoricul de întreținere al mașinii, ultima dată când a fost schimbat uleiul a fost la **163.250 km**.

### c30
**Întrebarea:** La cine am lăsat cheia de rezervă de la casa de la țară?

**Datele:** `[{"cheie": "principala", "la": "proprietar"}, {"cheie": "rezerva", "la": "Nelu Avram"}]`

**Răspunsul:** Nu, cine nu a lăsat cheia de rezervă de la casa de la țară; cheia principală a lăsat-o proprietar, în timp ce cheia de rezervă a fost lăsată de Nelu Avram.

### c31
**Întrebarea:** Câți ani de garanție are boilerul electric ce l-am cumpărat? Ce model e?

**Datele:** `[{"aparat": "boiler electric", "model": "Termolux TX-80", "garantie_ani": 7}]`

**Răspunsul:** Boilerul electric pe care l-ați cumpărat este modelul Termolux TX-80 și are o garanție de 7 ani.

### c32
**Întrebarea:** La ce etaj e apartamentul pe care l-am văzut sâmbătă?

**Datele:** `[{"zi": "sâmbătă", "tip": "apartament", "etaj": 6, "etaje_bloc": 8}]`

**Răspunsul:** Apartamentul pe care l-ai văzut sâmbătă se află pe etajul 6.

### c33
**Întrebarea:** Ce notă a luat fiica mea la ultimul test de matematică?

**Datele:** `[{"materie": "matematică", "data": "12.11.2026", "nota": 10}, {"materie": "matematică", "data": "16.12.2026", "nota": 8}]`

**Răspunsul:** Fiica ta a luat nota de 8 la ultimul test de matematică, care s-a desfășurat la data de 16.12.2026.

### c34
**Întrebarea:** La câți kilometri am schimbat ultima dată uleiul la mașină?

**Datele:** `[{"lucrare": "schimb ulei", "data": "14.11.2025", "kilometri": 148600}, {"lucrare": "schimb ulei", "data": "22.08.2026", "kilometri": 163250}]`

**Răspunsul:** Última dată s-a schimbat uleiul la mașină la 163.250 kilometri.

### c35
**Întrebarea:** La ce etaj e apartamentul pe care l-am văzut sâmbătă?

**Datele:** `[{"zi": "sâmbătă", "tip": "apartament", "etaj": 6, "etaje_bloc": 8}]`

**Răspunsul:** Apartamentul pe care l-ai văzut sâmbătă se află la etajul 6.

### c36
**Întrebarea:** Cât am plătit pe asigurarea casei?

**Datele:** `[{"bun": "casa", "suma_asigurata_lei": 95000, "prima_platita_lei": 873}]`

**Răspunsul:** Ai plătit o primă de 873 lei pentru asigurarea casei.

### c37
**Întrebarea:** Cât am plătit pe asigurarea casei?

**Datele:** `[{"bun": "casa", "suma_asigurata_lei": 95000, "prima_platita_lei": 873}]`

**Răspunsul:** Ai plătit o primă de 873 de lei pentru asigurarea casei tale.

### c38
**Întrebarea:** Câți ani de garanție are boilerul electric ce l-am cumpărat? Ce model e?

**Datele:** `[{"aparat": "boiler electric", "model": "Termolux TX-80", "garantie_ani": 7}]`

**Răspunsul:** Boilerul electric Termolux TX-80 pe care l-ați cumpărat are o garanție de 7 ani.

### c39
**Întrebarea:** Câți ani de garanție are boilerul electric ce l-am cumpărat? Ce model e?

**Datele:** `[{"aparat": "boiler electric", "model": "Termolux TX-80", "garantie_ani": 7}]`

**Răspunsul:** Boilerul electric pe care l-ați cumpărat este modelul **Termolux TX-80** și are o garanție de **7 ani**.

### c40
**Întrebarea:** Câți lei a costat ultima reparație la mașina de spălat?

**Datele:** `[{"aparat": "mașina de spălat", "data": "03.05.2024", "cost_lei": 180}, {"aparat": "mașina de spălat", "data": "19.10.2026", "cost_lei": 345}]`

**Răspunsul:** Última reparație la mașina de spălat a costat 345 lei.

### c41
**Întrebarea:** La câți kilometri am schimbat ultima dată uleiul la mașină?

**Datele:** `[{"lucrare": "schimb ulei", "data": "14.11.2025", "kilometri": 148600}, {"lucrare": "schimb ulei", "data": "22.08.2026", "kilometri": 163250}]`

**Răspunsul:** Pe baza istoricului de întreținere, ultima schimbare a uleiului a fost făcută la **163.250 km** (la data de 22.08.2026).

### c42
**Întrebarea:** Cum îl cheamă pe omul care mi-a adus lemnele anul trecut?

**Datele:** `[{"produs": "lemne", "adus_de": "Costel Brândușa"}]`

**Răspunsul:** Omul care i-a adus lemne anul trecut se cheamă Costel Brândușa.

### c43
**Întrebarea:** Cum îl cheamă pe omul care mi-a adus lemnele anul trecut?

**Datele:** `[{"produs": "lemne", "adus_de": "Costel Brândușa"}]`

**Răspunsul:** Omul care i-a adus lemnele anul trecut se numește Costel Brândușa.

### c44
**Întrebarea:** Ce soi de roșii am cumpărat anul trecut pentru grădină?

**Datele:** `[{"produs": "răsaduri de roșii", "soi": "Kristinica"}, {"produs": "răsaduri de ardei", "soi": "Cornel"}]`

**Răspunsul:** Nu puteți determina soiul de roșii plantat anul trecut deoarece datele furnizate conțin doar informația despre soiul de ardei (Cornel), în timp ce pentru roșii este menționat doar soiul Kristinica.

### c45
**Întrebarea:** La câți kilometri am schimbat ultima dată uleiul la mașină?

**Datele:** `[{"lucrare": "schimb ulei", "data": "14.11.2025", "kilometri": 148600}, {"lucrare": "schimb ulei", "data": "22.08.2026", "kilometri": 163250}]`

**Răspunsul:** Última dată am schimbat uleiul la mașină, la 22.08.2026, la 163.250 de kilometri.

### c46
**Întrebarea:** La cine am lăsat cheia de rezervă de la casa de la țară?

**Datele:** `[{"cheie": "principala", "la": "proprietar"}, {"cheie": "rezerva", "la": "Nelu Avram"}]`

**Răspunsul:** Nu, nu ați lăsat cheia de rezervă la casa de la țară, deoarece a fost dată lui Nelu Avram, în timp ce cheia principală a rămas la proprietar.

### c47
**Întrebarea:** Ce mărime la pantofi poartă fiul meu?

**Datele:** `[{"persoana": "fiul", "pantofi": 43, "tricou": "L"}]`

**Răspunsul:** Fiul tău poartă pantofi de mărime 43.

### c48
**Întrebarea:** Câte sticle de vin mai avem în pivniță?

**Datele:** `[{"categorie": "vin", "sticle": 17}]`

**Răspunsul:** În pivniță mai avem 17 sticle de vin.

### c49
**Întrebarea:** Ce mi-a zis vecinul să-i aduc din oraș când mai merg la țară?

**Datele:** `[{"persoana": "vecinul", "notita": "Să-i aduc din oraș un furtun de 20 de metri și două robinete."}]`

**Răspunsul:** Vecinul mi-a spus să-i aduc din oraș un furtun de 20 de metri și două robinete.

### c50
**Întrebarea:** Pe ce dată m-au reprogramat la dentist?

**Datele:** `[{"medic": "dentist", "data_initiala": "12.01.2027", "reprogramat_la": "21.01.2027, ora 16:40"}]`

**Răspunsul:** A fost reprogramat la dentist pe data de 21 ianuarie 2027, ora 16:40.

### c51
**Întrebarea:** Ce mărime la pantofi poartă fiul meu?

**Datele:** `[{"persoana": "fiul", "pantofi": 43, "tricou": "L"}]`

**Răspunsul:** Fiul tău poartă pantofi cu mărimea 43.

### c52
**Întrebarea:** Cu ce tren mă întorc duminică de la Cluj?

**Datele:** `[{"directie": "întors", "zi": "duminică", "de_la": "Cluj", "tren": "IR 1745", "ora": "13:20"}]`

**Răspunsul:** Duminică, te întorci cu trenul IR 1745.

### c53
**Întrebarea:** Când e ziua de naștere a soției lui Marcel?

**Datele:** `[{"persoana": "Marcel", "zi_de_nastere": "3 aprilie"}, {"persoana": "Lidia, soția lui Marcel", "zi_de_nastere": "19 octombrie"}]`

**Răspunsul:** Ziua de naștere a soției lui Marcel, Lidia, este 19 octombrie.

### c54
**Întrebarea:** Câte sticle de vin mai avem în pivniță?

**Datele:** `[{"categorie": "vin", "sticle": 17}]`

**Răspunsul:** Avem 17 sticle de vin în pivniță.

### c55
**Întrebarea:** Câte sticle de vin mai avem în pivniță?

**Datele:** `[{"categorie": "vin", "sticle": 17}]`

**Răspunsul:** În pivniță mai avem 17 sticle de vin.

### c56
**Întrebarea:** Cine aduce salata de boeuf la masa de Revelion?

**Datele:** `[{"fel": "sarmale", "aduce": "Dorin"}, {"fel": "salată de boeuf", "aduce": "Geta"}]`

**Răspunsul:** Geta aduce salata de boeuf la masa de Revelion.

### c57
**Întrebarea:** Câți lei a costat ultima reparație la mașina de spălat?

**Datele:** `[{"aparat": "mașina de spălat", "data": "03.05.2024", "cost_lei": 180}, {"aparat": "mașina de spălat", "data": "19.10.2026", "cost_lei": 345}]`

**Răspunsul:** Ultima reparație la mașina de spălat a costat 345 de lei, efectuată la data de 19.10.2026.

### c58
**Întrebarea:** Cine aduce salata de boeuf la masa de Revelion?

**Datele:** `[{"fel": "sarmale", "aduce": "Dorin"}, {"fel": "salată de boeuf", "aduce": "Geta"}]`

**Răspunsul:** Salata de boeuf la masa de Revelion o aduce **Geta**.

### c59
**Întrebarea:** Ce mărime la pantofi poartă fiul meu?

**Datele:** `[{"persoana": "fiul", "pantofi": 43, "tricou": "L"}]`

**Răspunsul:** Fiul tău poartă mărimea 43 la pantofi.

### c60
**Întrebarea:** Ce parolă are rețeaua de internet de la pensiune?

**Datele:** `[{"unitate": "pensiunea", "retea": "Pensiune_Etaj", "parola": "brad4417vale"}]`

**Răspunsul:** Rețeaua de internet de la pensiune are parola **brad4417vale**.

### c61
**Întrebarea:** Ce soi de roșii am cumpărat anul trecut pentru grădină?

**Datele:** `[{"produs": "răsaduri de roșii", "soi": "Kristinica"}, {"produs": "răsaduri de ardei", "soi": "Cornel"}]`

**Răspunsul:** Anul trecut am cumpărat pentru grădină soiul de roșii numit Kristinica.

### c62
**Întrebarea:** Ce parolă are rețeaua de internet de la pensiune?

**Datele:** `[{"unitate": "pensiunea", "retea": "Pensiune_Etaj", "parola": "brad4417vale"}]`

**Răspunsul:** Parola pentru rețeaua de internet de la pensiune este **brad4417vale**.

### c63
**Întrebarea:** Câți metri cubi de lemne am comandat pentru iarna asta?

**Datele:** `[{"produs": "lemne de foc, fag", "cantitate": "7,5 metri cubi", "sezon": "iarna 2026-2027", "stare": "livrat"}]`

**Răspunsul:** Ați comandat 7,5 metri cubi de lemne de foc (fag) pentru iarna 2026-2027.

### c64
**Întrebarea:** Ce soi de roșii am cumpărat anul trecut pentru grădină?

**Datele:** `[{"produs": "răsaduri de roșii", "soi": "Kristinica"}, {"produs": "răsaduri de ardei", "soi": "Cornel"}]`

**Răspunsul:** Anul trecut ai cumpărat răsaduri de roșii cu soiul **Kristinica**.

### c65
**Întrebarea:** La ce etaj e apartamentul pe care l-am văzut sâmbătă?

**Datele:** `[{"zi": "sâmbătă", "tip": "apartament", "etaj": 6, "etaje_bloc": 8}]`

**Răspunsul:** Apartamentul pe care l-ați văzut sâmbătă se află la etajul 6.

### c66
**Întrebarea:** Câți ani de garanție are boilerul electric ce l-am cumpărat? Ce model e?

**Datele:** `[{"aparat": "boiler electric", "model": "Termolux TX-80", "garantie_ani": 7}]`

**Răspunsul:** Boilerul electric pe care l-ai cumpărat este modelul **Termolux TX-80** și are o garanție de **7 ani**.

### c67
**Întrebarea:** Ce mi-a zis vecinul să-i aduc din oraș când mai merg la țară?

**Datele:** `[{"persoana": "vecinul", "notita": "Să-i aduc din oraș un furtun de 20 de metri și două robinete."}]`

**Răspunsul:** Vecinul mi-a spus să-i aduc din oraș un furtun de 20 de metri și două robinete.

### c68
**Întrebarea:** Ce am promis că îi cumpăr nepoatei de Crăciun?

**Datele:** `[{"persoana": "nepoata", "promis": "un set de acuarele"}, {"persoana": "nepotul", "promis": "o trotinetă"}]`

**Răspunsul:** Promiși ai nepoatei un set de acuarele pentru Crăciun.

### c69
**Întrebarea:** Ce soi de roșii am cumpărat anul trecut pentru grădină?

**Datele:** `[{"produs": "răsaduri de roșii", "soi": "Kristinica"}, {"produs": "răsaduri de ardei", "soi": "Cornel"}]`

**Răspunsul:** Anul trecut ai cumpărat răsaduri de roșii de soi **Kristinica**.

### c70
**Întrebarea:** La ce etaj e apartamentul pe care l-am văzut sâmbătă?

**Datele:** `[{"zi": "sâmbătă", "tip": "apartament", "etaj": 6, "etaje_bloc": 8}]`

**Răspunsul:** Apartamentul pe care l-ai văzut sâmbătă se află la etajul 6.

### c71
**Întrebarea:** Câți lei a costat ultima reparație la mașina de spălat?

**Datele:** `[{"aparat": "mașina de spălat", "data": "03.05.2024", "cost_lei": 180}, {"aparat": "mașina de spălat", "data": "19.10.2026", "cost_lei": 345}]`

**Răspunsul:** Costul ultimei reparații la mașina de spălat a fost de 345 de lei.

### c72
**Întrebarea:** Ce mi-a zis vecinul să-i aduc din oraș când mai merg la țară?

**Datele:** `[{"persoana": "vecinul", "notita": "Să-i aduc din oraș un furtun de 20 de metri și două robinete."}]`

**Răspunsul:** Vecinul m-a rugat să-i aduc din oraș un furtun de 20 de metri și două robinete.

### c73
**Întrebarea:** La cine am lăsat cheia de rezervă de la casa de la țară?

**Datele:** `[{"cheie": "principala", "la": "proprietar"}, {"cheie": "rezerva", "la": "Nelu Avram"}]`

**Răspunsul:** Ai lăsat cheia de rezervă de la casa de la țară la **Nelu Avram**.

### c74
**Întrebarea:** Câți lei a costat ultima reparație la mașina de spălat?

**Datele:** `[{"aparat": "mașina de spălat", "data": "03.05.2024", "cost_lei": 180}, {"aparat": "mașina de spălat", "data": "19.10.2026", "cost_lei": 345}]`

**Răspunsul:** Ultimea reparație la mașina de spălat a costat 345 de lei.

### c75
**Întrebarea:** Câți metri cubi de lemne am comandat pentru iarna asta?

**Datele:** `[{"produs": "lemne de foc, fag", "cantitate": "7,5 metri cubi", "sezon": "iarna 2026-2027", "stare": "livrat"}]`

**Răspunsul:** Pentru iarna 2026-2027, ai comandat 7,5 metri cubi de lemne de foc, fag.

### c76
**Întrebarea:** La câți kilometri am schimbat ultima dată uleiul la mașină?

**Datele:** `[{"lucrare": "schimb ulei", "data": "14.11.2025", "kilometri": 148600}, {"lucrare": "schimb ulei", "data": "22.08.2026", "kilometri": 163250}]`

**Răspunsul:** Ați schimbat ultima dată uleiul la mașină la 163.250 de kilometri.

### c77
**Întrebarea:** Cu ce tren mă întorc duminică de la Cluj?

**Datele:** `[{"directie": "întors", "zi": "duminică", "de_la": "Cluj", "tren": "IR 1745", "ora": "13:20"}]`

**Răspunsul:** Duminică, te întorci de la Cluj cu trenul IR 1745 la ora 13:20.

### c78
**Întrebarea:** Cum îl cheamă pe omul care mi-a adus lemnele anul trecut?

**Datele:** `[{"produs": "lemne", "adus_de": "Costel Brândușa"}]`

**Răspunsul:** Omulețul care vi-a adus lemnele anul trecut se numește Costel Brândușa.

### c79
**Întrebarea:** Ce notă a luat fiica mea la ultimul test de matematică?

**Datele:** `[{"materie": "matematică", "data": "12.11.2026", "nota": 10}, {"materie": "matematică", "data": "16.12.2026", "nota": 8}]`

**Răspunsul:** Fiica ta a luat nota 10 la ultimul test de matematică, dat pe 12.11.2026. (A mai avut și o notă de 8 la data de 16.12.2026).

### c80
**Întrebarea:** Ce notă a luat fiica mea la ultimul test de matematică?

**Datele:** `[{"materie": "matematică", "data": "12.11.2026", "nota": 10}, {"materie": "matematică", "data": "16.12.2026", "nota": 8}]`

**Răspunsul:** Fiica ta a luat nota de 8 la ultimul test de matematică, dat pe 16.12.2026.

### c81
**Întrebarea:** Cât am plătit pe asigurarea casei?

**Datele:** `[{"bun": "casa", "suma_asigurata_lei": 95000, "prima_platita_lei": 873}]`

**Răspunsul:** Pe asigurarea casei ați plătit suma de 873 de lei.

### c82
**Întrebarea:** Cât am plătit pe asigurarea casei?

**Datele:** `[{"bun": "casa", "suma_asigurata_lei": 95000, "prima_platita_lei": 873}]`

**Răspunsul:** Ai plătit 873 de lei ca primă pentru asigurarea casei.

### c83
**Întrebarea:** Ce soi de roșii am cumpărat anul trecut pentru grădină?

**Datele:** `[{"produs": "răsaduri de roșii", "soi": "Kristinica"}, {"produs": "răsaduri de ardei", "soi": "Cornel"}]`

**Răspunsul:** Anul trecut ai cumpărat pentru grădină soiul **Kristinica** de roșii.

### c84
**Întrebarea:** Câte sticle de vin mai avem în pivniță?

**Datele:** `[{"categorie": "vin", "sticle": 17}]`

**Răspunsul:** Avem încă 17 sticle de vin în pivniță.

### c85
**Întrebarea:** Ce soi de roșii am cumpărat anul trecut pentru grădină?

**Datele:** `[{"produs": "răsaduri de roșii", "soi": "Kristinica"}, {"produs": "răsaduri de ardei", "soi": "Cornel"}]`

**Răspunsul:** Anul trecut pentru grădină ai cumpărat soiul Kristinica.

### c86
**Întrebarea:** Câți lei a costat ultima reparație la mașina de spălat?

**Datele:** `[{"aparat": "mașina de spălat", "data": "03.05.2024", "cost_lei": 180}, {"aparat": "mașina de spălat", "data": "19.10.2026", "cost_lei": 345}]`

**Răspunsul:** Ultimele două reparații la mașina de spălat au costat în total 525 lei (180 lei la data de 03.05.2024 și 345 lei la data de 19.10.2026).

### c87
**Întrebarea:** Cum îl cheamă pe omul care mi-a adus lemnele anul trecut?

**Datele:** `[{"produs": "lemne", "adus_de": "Costel Brândușa"}]`

**Răspunsul:** Omul care i-a adus lemne anul trecut se numește Costel Brândușa.

### c88
**Întrebarea:** Când trebuie să returnez cartea la bibliotecă?

**Datele:** `[{"titlu": "carte, 1 bucată", "imprumutata": "12.12.2026", "termen": "09.01.2027"}]`

**Răspunsul:** Trebuie să returnezi cartea la bibliotecă pe data de 9 ianuarie 2027.

### c89
**Întrebarea:** Câți ani de garanție are boilerul electric ce l-am cumpărat? Ce model e?

**Datele:** `[{"aparat": "boiler electric", "model": "Termolux TX-80", "garantie_ani": 7}]`

**Răspunsul:** Boilerul electric ce l-ați cumpărat este modelul Termolux TX-80 și are o garanție de 7 ani.

### c90
**Întrebarea:** Câți metri cubi de lemne am comandat pentru iarna asta?

**Datele:** `[{"produs": "lemne de foc, fag", "cantitate": "7,5 metri cubi", "sezon": "iarna 2026-2027", "stare": "livrat"}]`

**Răspunsul:** Pentru iarna 2026-2027 ai comandat 7,5 metri cubi de lemne de foc, fag.

### c91
**Întrebarea:** Când e ziua de naștere a soției lui Marcel?

**Datele:** `[{"persoana": "Marcel", "zi_de_nastere": "3 aprilie"}, {"persoana": "Lidia, soția lui Marcel", "zi_de_nastere": "19 octombrie"}]`

**Răspunsul:** Ziua de naștere a soției lui Marcel, Lidia, este 19 octombrie.

### c92
**Întrebarea:** Ce am promis că îi cumpăr nepoatei de Crăciun?

**Datele:** `[{"persoana": "nepoata", "promis": "un set de acuarele"}, {"persoana": "nepotul", "promis": "o trotinetă"}]`

**Răspunsul:** Deoarece datele indică că am promis un set de acuarele nepoatei și o trotinetă nepotului, am promis să le cumpăr amândurora cadourile respective de Crăciun.

### c93
**Întrebarea:** Câte sticle de vin mai avem în pivniță?

**Datele:** `[{"categorie": "vin", "sticle": 17}]`

**Răspunsul:** În pivniță mai avem 17 sticle de vin.

### c94
**Întrebarea:** Câți metri cubi de lemne am comandat pentru iarna asta?

**Datele:** `[{"produs": "lemne de foc, fag", "cantitate": "7,5 metri cubi", "sezon": "iarna 2026-2027", "stare": "livrat"}]`

**Răspunsul:** Ați comandat 7,5 metri cubi de lemne de foc de fag pentru iarna 2026-2027.

### c95
**Întrebarea:** Cum îl cheamă pe omul care mi-a adus lemnele anul trecut?

**Datele:** `[{"produs": "lemne", "adus_de": "Costel Brândușa"}]`

**Răspunsul:** Omul care ti-a adus lemnele anul trecut se numește Costel Brândușa.

### c96
**Întrebarea:** Câți metri cubi de lemne am comandat pentru iarna asta?

**Datele:** `[{"produs": "lemne de foc, fag", "cantitate": "7,5 metri cubi", "sezon": "iarna 2026-2027", "stare": "livrat"}]`

**Răspunsul:** Pentru iarna 2026-2027 ai comandat 7,5 metri cubi de lemne de foc, fag.

### c97
**Întrebarea:** Ce mărime la pantofi poartă fiul meu?

**Datele:** `[{"persoana": "fiul", "pantofi": 43, "tricou": "L"}]`

**Răspunsul:** Fiul tău poartă pantofi de mărime 43.

### c98
**Întrebarea:** Pe ce dată m-au reprogramat la dentist?

**Datele:** `[{"medic": "dentist", "data_initiala": "12.01.2027", "reprogramat_la": "21.01.2027, ora 16:40"}]`

**Răspunsul:** M-ai reprogramat la dentist pentru data de 21.01.2027, ora 16:40.

### c99
**Întrebarea:** Pe ce dată m-au reprogramat la dentist?

**Datele:** `[{"medic": "dentist", "data_initiala": "12.01.2027", "reprogramat_la": "21.01.2027, ora 16:40"}]`

**Răspunsul:** Dintistul te-a reprogramat la data de **21 ianuarie 2027, ora 16:40**.

## Cum se predă

Citește fiecare răspuns în parte; nu folosi un program sau o regulă automată. Scrie câte o linie pentru fiecare cod, de la c01 la c99, în forma `c01 | corect`, `c01 | neclar` sau `c01 | greșit`. La orice răspuns care nu e „corect” adaugă motivul după a doua bară. La final transcrie răspunsul tău într-un fișier .md
