# 4 · Cine ia fiecare decizie?

**D1.** Propunem un monolit modular cu bază relațională și lucrător pentru operații lente. O comandă și înregistrarea lucrării viitoare intră în aceeași tranzacție. Lucrătorul citește lucrările persistate. Patru microservicii ar permite lansări independente, dar ar cere coordonarea rezervării și închiderii sesiunii peste rețea. Pentru pilot, costul operațional și riscul de inconsistență cântăresc mai mult decât scalarea independentă.

| Componentă | Decide și garantează | Dependențe permise |
|---|---|---|
| A · Agenți | Analistul selectează competențe din fișele filtrate. Generatorul alcătuiește planul. Intervievatorul prezintă următoarea întrebare din plan prin reguli deterministe. Evaluatorul propune observații. | Primește date minimizate și folosește portul de limbaj B. Nu scrie în baza de date. |
| B · Acces la modele | Calculează plafonul apelului, clasifică erori, aplică timpi și reîncercări, gestionează registrul costurilor. | Adaptor furnizor sau simulator. Folosește tranzacția oferită de C pentru rezervare și verificarea operației. |
| C · Backend și securitate | Autentifică, autorizează, gestionează profilul, validează structura rezultatelor, aplică tranzițiile și persistă. | Invocă A prin lucrător. Leagă porturile la implementări. Nu interpretează calitatea pedagogică. |
| D · Web și livrare | Afișează starea confirmată, păstrează cheia la retrimitere, construiește imaginea și rulează verificările în CI. | Doar API-ul C. Nicio cheie de furnizor în browser sau imagine. |

**D2.** Interfața trimite profilul prin formular, pornește sesiunea cu cheia cererii și citește reprezentarea (ID, stare, k, întrebare curentă sau motiv sau raport). Trimite răspunsul cu ID și poziție. Un cursor local în browser ar devia după reîmprospătare sau în două file. Autoritatea pe server adaugă o citire, dar asigură I2.

**D3.** A cere prin B o operație cu ID, scop, date structurate și schemă de ieșire. B întoarce rezultat sau eroare clasificată. Simulatorul poate reda succes, timeout și rezultat invalid în ordine prestabilită. Un singur prompt pentru tot interviul ar reduce apelurile, dar ar amesteca alegerea criteriilor cu evaluarea răspunsurilor. Fixăm criteriile înainte și folosim apeluri distincte pentru analiză, generare și evaluare. Intervievatorul nu consumă buget suplimentar. CV-ul brut rămâne în C. Răspunsurile pot conține accidental date personale, risc rămas deschis.

**D4.** Registrul comun din [protocol](contracte.md) sacrifică temporar disponibilitatea bugetului în schimbul unei limite stricte. Un contor actualizat doar la răspuns ar omite apelurile în zbor.

### Schimbare analizată, în afara versiunii de bază

Dacă C3 permite o singură clarificare opțională imediat după primul răspuns, regula „k=3 declanșează evaluarea” devine falsă. Traseul 1, 1a, 2 are trei răspunsuri, dar mai lipsește 3.

- C2 păstrează trei întrebări principale. C4 cere observații și pentru clarificarea adresată. Modelul adaugă cheia (sesiune, poziție principală, tip) și legătura cu părintele. I2 devine prefix al traseului decis, I3 cere acoperirea întregului traseu.
- A decide necesitatea clarificării după 1. C intră în Decizie, persistă alegerea o singură dată și expune 1a sau 2. Un răspuns duplicat la 1 nu repetă decizia. Evaluarea începe după întrebarea principală 3.
- B rezervă separat operația. Propunem ca lipsa de buget pentru pasul opțional să ducă direct la 2, cu motiv păstrat. D arată „clarificare la 1” și elimină progresul calculat din numărul brut de răspunsuri.
- Verificări noi necesare pentru ambele ramuri, reconectare după 1a, refuzul unei a doua clarificări și raportul cu patru poziții. Autorizarea și formula I4 rămân valabile. Modelul executabil actual nu acoperă această extensie.
