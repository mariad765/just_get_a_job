# 3 · Contracte și comportament

Toate comenzile candidatului cer autentificare și verificarea proprietății pe server (C5, I1). O încălcare oprește comanda fără efecte de domeniu. Citirea se face din ultima versiune confirmată. Evenimentele interne provin de la lucrătorul autorizat, cu ID de sesiune, operație și încercare verificate.

| Operație | Obligații | Garanții și refuz |
|---|---|---|
| salvează(date, PDF) | C1, format verificat prin citire, text nevid | Păstrează documentul privat și noua versiune împreună sau niciuna. Extrage doar competențele permise din vocabularul catalogului. |
| pornește(versiune, cheie) | Versiune proprie validă, cheie nouă pentru cont | Creează o sesiune în Pregătire și programează analiza în aceeași tranzacție. Aceeași cheie cu aceleași date întoarce ID-ul inițial, alte date produc conflict. |
| publicăPlan(plan) | Pregătire, generare curentă, C2 verificat pe fișele selectate | Salvează integral și expune doar prima întrebare. Plan invalid duce la Eșuată. |
| răspunde(s, poziție, text) | Text nevid după eliminarea spațiilor marginale, stare Activă și poziție k+1 | Scrie unic sub blocarea sesiunii. Pentru o poziție deja salvată, înainte de verificarea stării, textul identic după curățare primește confirmarea inițială fără scriere, alt text produce conflict. Poziția viitoare este refuzată. |
| publicăRaport(s, rezultat) | Evaluare, încercare curentă, exact pozițiile 1–3 cu criteriile din plan și câmpurile C4 nevide | Salvează raportul și închide atomic. Rezultat curent invalid duce la Eșuată. Un rezultat vechi se ignoră pentru interviu. |
| abandonează(s) | Stare neterminală | Închide și invalidează operația curentă. Repetarea în Abandonată confirmă fără efect, în alte stări terminale produce conflict. |

### Tranziții pentru C2–C7

| Din | Eveniment și gardă | În | Efect persistent |
|---|---|---|---|
| Pregătire | analiză validă cu potrivire | Pregătire | fixează fișele și programează generarea |
| Pregătire | plan valid | Activă | fixează plan, k=0 |
| Activă | răspuns acceptat, k anterior 0 sau 1 | Activă | k crește, expune poziția următoare |
| Activă | răspuns acceptat, k anterior 2 | Evaluare | k=3, programează o singură evaluare |
| Evaluare | raport valid | Finalizată | raport disponibil |
| Pregătire sau Evaluare | primul timeout sau eroare temporară | aceeași | invalidează tentativa și programează o nouă încercare |
| Pregătire sau Evaluare | lipsă potrivire, rezultat invalid, eroare permanentă, buget insuficient sau a doua eroare temporară | Eșuată | păstrează motivul și istoricul |
| orice neterminală | abandon | Abandonată | oprește lucrările viitoare |

Tranzițiile neenumerate sunt refuzate, cu excepția citirilor și confirmărilor fără efect. Reconectarea citește starea, fără apel AI. Blocarea sesiunii serializează abandonul și publicarea. Dacă raportul câștigă, abandonul primește conflict. În ordinea inversă raportul se ignoră.

### Protocol de cost (I4–I5)

1. Într-o tranzacție blocăm întâi contul, apoi sesiunea. Verificăm operația încă activă și unicitatea perechii (operație, număr încercare). Pentru un maxim pozitiv m calculat din tarif și limitele de intrare și ieșire, cerem cheltuit + rezervat + m ≤ plafon la ambele niveluri. La succes înregistrăm rezervarea o singură dată. La refuz de buget nu trimitem apelul.
2. Lucrătorul trimite după confirmarea tranzacției, folosind ID-ul încercării pentru deduplicare la furnizor. După 15 secunde fără rezultat marchează timeout. Permitem o singură reîncercare per operație, după o secundă, cu rezervare proprie. Un timeout nu dovedește cost zero.
3. La confirmarea costului c între 0 și m, aceeași ordine de blocare permite înlocuirea rezervării cu c. Repetarea confirmării identice nu schimbă totalul. O valoare contradictorie se izolează pentru reconciliere. Rezultatul se aplică separat numai dacă operația și tentativa sunt încă actuale. Un lucrător de reconciliere verifică rezervările fără confirmare la furnizor. Dacă starea e necunoscută, rezervarea rămâne.
4. Presupunem deduplicare externă la retransmiterea tehnică a aceluiași ID. Fără ea, după o cădere între trimitere și confirmare, interzicem retransmiterea automată a aceluiași ID și cerem reconciliere.

**Argument.** Rezervarea este singura operație care crește suma angajată și are gardă comună. Decontarea o modifică prin c − m ≤ 0. Două verificări separate, fiecare citind 6 din 10 înainte să rezerve 3, ar permite 12. O constrângere unică pe răspunsuri nu rezolvă această cursă.

Pentru verificare presupunem tranzacții serializate. O bază de date distribuită fără această garanție cere revizuirea protocolului.
