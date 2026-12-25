# De la profil la feedback · cazuri de utilizare

![Cazurile candidatului și interacțiunile cu furnizorul](cazuri.png)

Actorul principal este candidatul autentificat. La fiecare comandă C verifică identitatea și proprietatea. O sesiune străină și un ID inexistent primesc același răspuns public. Furnizorul sprijină pregătirea și evaluarea. Raportul deja publicat se citește fără un nou apel. Cazurile detaliază [C1–C7](cerinte.md) și [contractele](contracte.md).

## UC1 · Configurarea profilului

**Intrare.** Ana are cont și selectează Backend, junior, full-time. Vrea ca experiența SQL din CV să conteze la simulare.

1. Ana trimite opțiunile și un PDF cu text.
2. C verifică prezența câmpurilor, dimensiunea în octeți și citirea PDF-ului. Compară termenii extrași cu vocabularul permis.
3. C persistă versiunea v1 și referința privată, apoi confirmă versiunea.

**Alternative.** Un PDF valid de 2 097 152 octeți trece testul de mărime. Un octet în plus, un document fără text sau o eroare de stocare lasă versiunea veche intactă. O modificare ulterioară creează v2. Sesiunile începute cu v1 continuă pe v1.

## UC2 · Pornirea simulării

**Intrare.** Ana deține v1. În exemplul fictiv, F7/v1, revizuită la 1 octombrie 2026, cere SQL și HTTP pentru combinația aleasă.

1. D generează o cheie pentru pornire. C persistă S1 și lucrarea de analiză împreună.
2. C filtrează fișele. A compară competențele permise cu cerințele și obține SQL. B verifică costul înaintea fiecărei operații.
3. Generatorul propune trei întrebări. C verifică structura, sursa, criteriile și acoperirea, fixează planul și expune prima întrebare.

**Alternative.** Repetarea cheii cu v1 întoarce S1. Aceeași cheie cu v2 produce conflict. Zero potriviri sau un plan duplicat duc la Eșuată. Ana poate corecta profilul și folosi o cheie nouă. Lipsa bugetului înainte de generare păstrează analiza și costul ei, fără plan parțial.

## UC3 · Răspuns și reluare

**Intrare.** S1 este Activă, k=0. Ana vede întrebarea despre indexare.

1. Ana trimite „Un index ajută mereu” pentru poziția 1.
2. C persistă răspunsul. La confirmare D citește întrebarea 2. Pentru 2 și 3 se repetă aceiași pași.
3. Salvarea poziției 3 programează evaluarea în aceeași tranzacție. D afișează Evaluare.

**Alternative.** Dacă se pierde prima confirmare, D repetă aceeași poziție și același text. După reîncărcarea paginii, citește direct starea salvată. Două file cu texte diferite la 1 produc o singură scriere. A doua primește conflict și recitește progresul. Spațiile singure sunt refuzate. Un duplicat la 3 nu programează o a doua evaluare.

## UC4 · Evaluare și consultarea raportului

**Intrare.** S1 are trei răspunsuri. Evaluarea este declanșată de ultimul răspuns chiar dacă Ana închide browserul.

1. Lucrătorul încarcă planul fixat și răspunsurile. B rezervă costul evaluării.
2. A propune câte o observație și un exercițiu pentru fiecare criteriu. C publică numai rezultatul curent complet.
3. Ana deschide S1. În Finalizată poate compara răspunsul 1 cu exercițiul despre selectivitate. Reîmprospătarea citește același raport.

**Alternative.** În Evaluare, Ana vede progresul. La primul timeout B păstrează rezervarea și încearcă încă o dată dacă există buget. La al doilea timeout sau la poziții 1,2,2, C păstrează răspunsurile în Eșuată fără raport. Un rezultat întârziat poate modifica doar registrul costurilor.

## UC5 · Abandon

**Intrare.** Ana cere oprirea în Pregătire, Activă sau Evaluare.

1. C blochează sesiunea și verifică starea actuală.
2. C înregistrează Abandonată, invalidează operația și împiedică pornirea lucrărilor ulterioare.
3. D afișează istoricul disponibil. Repetarea abandonului este inofensivă.

**Cursă.** Dacă publicarea raportului a fost confirmată prima, abandonul primește conflict și D arată Finalizată. Dacă abandonul câștigă, raportul nu devine vizibil. Costul efectiv rămâne datorat în ambele ordini.
