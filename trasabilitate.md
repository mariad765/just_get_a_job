# Trasabilitate și cerințe nefuncționale

[Specificație C1–C7](cerinte.md) → [cazuri](scenarii.md) → [invarianți](domeniu.md) → [contracte](contracte.md) → [decizii](decizii.md) → [teste](test_simulare.py).

Numele scurte din ultima coloană identifică metode din suitele A, B, C, D și Integrare. De exemplu, pentru C3 se poate rula `python3 -m unittest test_simulare.D.test_retea`. M indică o verificare manuală a proiectării, fără execuție într-o aplicație reală.

| Cerință | Caz | Contract și regulă | Decizie | Probă și rezultat cerut |
|---|---|---|---|---|
| C1 | UC1 | salvează, I1 | D1 | M1, PDF la limită acceptat, +1 octet refuzat, v1 intactă |
| C2 | UC2 | pornește și publicăPlan, I1–I2 | D3 | A.test_plan acceptă F7, A.test_duplicat și A.test_inventat refuză. M2 verifică cheia repetată |
| C3 | UC3 | răspunde, I2 | D2 | D.test_retea repetă poziția 2, C.test_conflict păstrează textul inițial |
| C4 | UC4 | publicăRaport, I3 | D3 | C.test_invalid respinge 1,2,2. Integrare.test_flux cere trei observații |
| C5 | UC1–5 | acces, I1 | D1 | C.test_acces refuză șase cereri. M3 compară răspunsul extern pentru ID străin și absent |
| C6 | UC2, UC4 | rezervare și decontare, I4–I5 | D4 | B.test_cont, B.test_sesiune, B.test_timeout, B.test_dublu izolează limitele și rezultatele tardive |
| C7 | UC5 | abandonează, I3 | D2, D4 | C.test_abandon și C.test_final acoperă ambele ordini. D.test_terminal blochează scrierea |

**Parcurgere M1–M3.** Aplicând garda C1 se obține acceptare la egalitate și refuz peste prag. În UC2 cheia deja înregistrată se rezolvă înainte de creare, deci numărul sesiunilor rămâne 1. În UC5, la verificarea proprietății, un ID absent și unul străin ies pe aceeași ramură publică. Aceste deducții nu validează un parser, izolarea bazei sau răspunsurile HTTP reale.

## Praguri propuse pentru pilot

| ID | Țintă și metodă de acceptare | Stadiu |
|---|---|---|
| N1 · timp | La 20 de clienți și 1 000 de citiri după 50 de încălzire, a 950-a latență în ordine crescătoare trebuie să fie ≤ 500 ms. Măsurăm de la cerere la răspuns în aceeași regiune, cu zero erori. | Test de încărcare necesar |
| N2 · toleranță la erori | Cel mult două apeluri per operație, la maximum 15 s fiecare, cu 1 s pauză. La două expirări, 31 s virtuale fără timpul cozii. | B.test_dublu și B.test_termen pe ceas virtual |
| N3 · confidențialitate | Zero PDF-uri brute, adrese de contact din profil sau tokenuri în 100 de cereri sintetice de analiză și jurnalele lor. Folosim marcaje unice și căutăm apariții inclusiv în erori. | Necesită API și colectare de loguri |
| N4 · consistență | Pentru 100 de perechi simultane de răspunsuri diferite pe aceeași poziție se cere exact o scriere și un conflict per pereche. Se numără și lucrările de evaluare la poziția 3. | Model serial verificat, concurența reală rămâne deschisă |
| N5 · cost | Zero depășiri la ambele niveluri după fiecare operație din cele 93 312 de trasee finite. O decontare repetată schimbă totalul de zero ori după prima confirmare. | [Model finit](model.py) și B.test_timeout |
| N6 · calitate | Doi evaluatori examinează independent 20 de interviuri fictive. Fiecare trebuie să considere cel puțin 54 din 60 de observații susținute de răspuns și să nu găsească experiențe inventate. Dezacordurile se consemnează separat. | Evaluare umană în așteptare |

Schimbarea cu întrebarea 1a afectează C2–C4, UC3–4, I2–I3 și numitorul N6. Pentru N4 declanșatorul devine ultima întrebare principală. [Analiza completă](decizii.md) explică de ce trei răspunsuri nu mai sunt suficiente.
