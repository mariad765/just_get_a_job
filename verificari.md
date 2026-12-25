# 5 · Verificare și revizuire

## Trasee analizate manual

| Cerință și regulă | Intrare și rezultat dedus din [contracte](contracte.md) | Ce rămâne de verificat |
|---|---|---|
| C1, C5 / I1 | După un PDF gol, Ana păstrează v1. Bob nu poate citi S1 nici dacă îi cunoaște ID-ul. Salvarea v2 nu mută S1. | Parserul PDF și autorizarea efectivă în API. |
| C2 / I2 | Pentru F7 și CV cu SQL, întrebările despre indexare, tranzacții SQL și metode HTTP pot forma un plan dacă fiecare are criteriu. Înlocuirea ultimei cu prima scrisă cu majuscule produce Eșuată. | Un paraprazaj poate păcăli filtrul. |
| C3 / I2 | Două file trimit texte diferite la poziția 1. Prima scriere fixează textul, a doua primește conflict. După reconectare se citește poziția 2. | Izolarea tranzacțiilor reale. |
| C4 / I3 | La k=3 un raport cu pozițiile 1, 2, 2 este invalid deși are trei intrări. Nu se publică un raport parțial. | Acuratețea observațiilor. |
| C6 / I4–I5 | Cont 6/10, două cereri de câte 3. Prima duce la 9, a doua este refuzată. După decontare la 1, totalul devine 7 și o nouă cerere de 3 încape exact. | Respectarea tarifului de către furnizor. |
| C7 / I3 | Din Evaluare, abandon apoi raport lasă Abandonată. Ordinea inversă lasă Finalizată. | Livrarea evenimentelor în producție. |

## Rezultate executabile v0.2

Din rădăcina proiectului rulați `python3 model.py` fără opțiunea de optimizare, care ar dezactiva aserțiunile. [Modelul](model.py) nu necesită chei sau biblioteci externe.

- Explorarea până la închiderea mulțimii stărilor a găsit 12 stări abstracte și 96 de perechi stare–eveniment. Verifică prefixul răspunsurilor, raportul, stabilitatea stărilor terminale și lipsa efectului evenimentului străin. Evenimentul „plan” comprimă analiza și generarea. Nu se modelează conținutul textelor sau autentificarea.
- Registrul a trecut 93 312 secvențe, adică două plafoane × 6⁶. A și R rezervă în prima sesiune, B în a doua. Literele mici decontează. Scenariile includ duplicate și ordini imposibile la nivelul agenților pentru a izola contabilitatea. Fiecare rezervare este 3 și fiecare decontare validă 1. Pașii sunt atomici prin ipoteză.
- Scenariile de evaluare au trecut pentru refuzul reîncercării, rezultat vechi repetat urmat de succes și două timeouturi urmate de rezultat tardiv. Evenimentele simulate nu măsoară timpul real. Nu am testat un serviciu AI sau o aplicație web.

## Revizuirea deciziei D4

Codex, GPT-6, a avut rol de analist pe baza descrierii echipei și a cerințelor AMSS. Un agent evaluator Codex în context separat, fără istoricul conversației, a primit fișierele de cerințe, domeniu, contracte, decizii și [modelul v0.1](model_v01.py). Întrebarea a fost dacă timeoutul și reîncercarea păstrează ambele plafoane și împiedică un rezultat vechi să avanseze interviul. Evaluatorul a verificat și concordanța dintre afirmații și teste.

**Constatare confirmată.** La plafon de cont 10 și minimum 3 în B, sesiunea A nu poate trece de 7. Garda ei de 8 putea lipsi fără ca testele să observe. Analistul a eliminat temporar garda într-o copie v0.1 și toate cele 46 656 de secvențe au trecut. În v0.2, cu plafonul suplimentar 12, aceeași eliminare produce AssertionError. Exemplul minim este 3 deja în A, încă 3 rezervate și încă 3 cerute după timeout. Totalul contului ar fi permis, dar A ar ajunge la 9.

**Decizie propusă după verificare.** Păstrăm protocolul D4, extindem verificarea și precizăm în sinteză limita testului. Evaluatorul a observat și că R putea apărea înaintea lui A. Păstrăm această libertate doar în testul izolat al registrului. În scenariul integrat, prima încercare expiră, R devine curentă și rezultatul vechi reduce costul o singură dată, fără să publice raport. Cu 1 consumat inițial în A, două rezervări de 3 duc la 7, decontarea veche la 5, iar cea curentă la 3.

Revizuirea AI nu consemnează o aprobare umană. Echipa trebuie să confirme pragurile, să examineze rezultatele și să reia revizuirea dacă modifică regulile.
