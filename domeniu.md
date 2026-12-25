# 2 · Identitate și reguli

Exemplele sunt fictive. Un **cont** reprezintă candidatul printr-un ID stabil, independent de adresa de e-mail. **Profilul** este configurația lui curentă. Fiecare salvare validă produce o versiune imutabilă cu opțiunile și referința la versiunea CV-ului. Două salvări identice pot avea numere diferite.

```mermaid
erDiagram
    CONT ||--o{ VERSIUNE_PROFIL : detine
    VERSIUNE_PROFIL ||--o{ SESIUNE : fundamenteaza
    SESIUNE ||--o| PLAN : fixeaza
    PLAN ||--|{ INTREBARE : ordoneaza
    FISA_VERSIONATA ||--o{ INTREBARE : justifica
    INTREBARE ||--o| RASPUNS : primeste
    SESIUNE ||--o| RAPORT : produce
    SESIUNE ||--o{ INCERCARE : finanteaza
```

**Sesiunea** este o încercare de pregătire cu ID propriu. Două sesiuni pe aceeași versiune pot primi planuri diferite. **Fișa** descrie cerințe pentru o configurație și are cheie (sursă, revizie). Păstrăm revizia consultată pentru a explica ulterior alegerea întrebării. O fișă nouă nu schimbă retrospectiv criteriul.

**Planul** aparține unei singure sesiuni. O întrebare are cheia (sesiune, poziție), text, competență, criteriu și referință la fișă. Eliminăm duplicatele de text după normalizarea spațiilor și a literelor. Reformulările semantic echivalente pot trece. Un **răspuns** are cheia întrebării. Raportul are cheia sesiunii și câte o intrare pentru fiecare poziție. Nu folosim textul ca identitate, fiindcă „Ce este o tranzacție?” poate apărea în două simulări.

**Operația logică** este o sarcină a unui agent într-o sesiune. **Încercarea** este o trimitere individuală către furnizor cu ID unic, maxim rezervat și eventual cost decontat. Două încercări ale aceleiași operații pot fi facturate chiar dacă folosim un singur rezultat.

### Invarianți

- I1. Proprietarul sesiunii rezultă din versiunea profilului și rămâne același. Schimbarea profilului curent nu schimbă versiunea sesiunii.
- I2. Un plan publicat este fix și valid conform C2. Pozițiile cu răspuns sunt exact 1…k, cu 0 ≤ k ≤ 3. Fără plan, k = 0.
- I3. Raportul există exact în starea Finalizată și acoperă toate cele trei răspunsuri. Stările terminale nu mai acceptă modificări ale interviului. Decontarea rămâne posibilă.
- I4. Pentru fiecare sesiune și cont, 0 ≤ cheltuit + rezervat ≤ plafon. Totalul contului însumează sesiunile sale, inclusiv cele închise. Propunem un plafon cumulativ fix pentru pilot.
- I5. O încercare se decontează cel mult o dată. Numai rezultatul încercării curente poate avansa operația.

**Probă de distincție.** Ana pornește S1 cu v1 backend, apoi salvează v2 frontend și pornește S2. S1/1 și S2/1 pot avea același text. Un răspuns la S1/1 nu completează S2/1. Citirea profilului curent în evaluarea S1 ar introduce criterii frontend. Referința la v1 previne eroarea, dar obligă la o politică de retenție pentru versiunile vechi.

La trecerea la [contracte](contracte.md) alegem sesiunea ca unitate de consistență pentru răspunsuri. I4 depășește această limită când două sesiuni consumă simultan.
