"""Model finit pentru C3–C7. Fiecare pas reprezintă o tranzacție."""
from itertools import product

def pas(stare, act):
    faza, rasp, raport = stare
    if faza in ('final', 'abandon', 'esec') or act == 'strain':
        return stare
    if act == 'stop':
        return ('abandon', rasp, False)
    if faza == 'preg' and act == 'plan':
        return ('activ', (), False)
    if faza in ('preg', 'eval') and act == 'invalid':
        return ('esec', rasp, False)
    if faza == 'activ' and act == len(rasp)+1:
        return ('eval' if act == 3 else 'activ', rasp+(act,), False)
    if faza == 'eval' and act == 'raport':
        return ('final', rasp, True)
    return stare

initial = ('preg', (), False)
actiuni = ['plan', 1, 2, 3, 'raport', 'invalid', 'stop', 'strain']
vazute = {initial}
coada = [initial]
while coada:
    s = coada.pop()
    for a in actiuni:
        t = pas(s, a)
        f, r, exista = t
        assert r in [(), (1,), (1,2), (1,2,3)]
        assert exista == (f == 'final')
        if f in ('eval','final'):
            assert len(r) == 3
        if s[0] in ('final','abandon','esec') or a == 'strain' or a in s[1]:
            assert t == s
        if t not in vazute:
            vazute.add(t)
            coada.append(t)
print(len(vazute), 'stări,', len(vazute)*len(actiuni), 'perechi stare-eveniment')
s = initial
for a in ['plan',1,1,3,2,3]:
    s = pas(s,a)
assert s == ('eval',(1,2,3),False)
assert pas(pas(s,'stop'),'raport')[0] == 'abandon'
assert pas(pas(s,'raport'),'stop')[0] == 'final'

def buget(ordine):
    # A și B sunt sesiuni, R este reîncercarea din A.
    sume = {'A':3, 'B':3}
    deschise, inchise = {}, set()
    for eveniment in ordine:
        i = eveniment.upper()
        cont = 'A' if i == 'R' else i
        if eveniment.isupper() and i not in inchise and i not in deschise:
            if sume[cont]+3 <= 8 and sum(sume.values())+3 <= 10:
                deschise[i] = 3
                sume[cont] += 3
        elif eveniment.islower() and i in deschise:
            sume[cont] += 1-deschise.pop(i)
            inchise.add(i)
        assert max(sume.values()) <= 8 and sum(sume.values()) <= 10
        assert sum(sume.values()) == 6+sum(deschise.values())+len(inchise)
    return sume, deschise

assert buget('ABR') == ({'A':6,'B':3},{'A':3})
assert buget('AaaR') == ({'A':7,'B':3},{'R':3})
for ordine in product('ABRabr', repeat=6):
    buget(ordine)
print(6**6, 'secvențe de buget verificate')
