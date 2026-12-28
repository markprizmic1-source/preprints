"""usage: python3 -I check.py CYPHERSOLVER_CLONE [fit]   (transcriptions.txt and values.tsv beside it)
Recounts every share in the paper. Each telegram is decoded with targets/kodst1920/key.tsv; a unit is 'key' if its key
value is grade A or B (and not corrected in values.tsv); 'supported' if its key value is grade C and fits, or values.tsv
gives it tier A, B or O; 'conjecture' if values.tsv gives tier C; otherwise unread. A word counts by its weakest unit.
'strict' leaves out tier B. With 'fit' it re-derives each digit order with CypherSolver fit.py (target's pass rule:
margin >= 12 and >= 15 above the best of 10 in-group digit shuffles) and runs 2,000 random orders (key A/B hits)."""
import csv, sys, os, random
H = os.path.dirname(os.path.abspath(__file__)); R = sys.argv[1]
def tsv(p): return list(csv.DictReader([l for l in open(p, encoding='utf-8') if not l.startswith('#')], delimiter='\t', quoting=csv.QUOTE_NONE))
K = {r['unit']: r for r in tsv(R + '/targets/kodst1920/key.tsv') if r['unit'] and r['value']}
V = {r['unit']: r for r in tsv(H + '/values.tsv')}
T, TAU, k = {}, {}, None
for l in open(H + '/transcriptions.txt', encoding='utf-8'):
    if l[0] == '#': continue
    if l[0] == '@':
        f = [x.strip() for x in l[1:].split('|')]; k = f[0]; TAU[k] = f[2]; T[k] = []
    else: T[k] += l.split()
# word division: word|first-last unit (1-based)
W = {
'9387': "Rząd|1 polski|2 wysłał|3-5 do|6 Moskwy|7 depeszę|8 w|9 której|10-12 stwierdzając|13-14 iż|15 Sowiety|16-17 usiłują|18-19 przedłużyć|20-22 stan|23 wojny|24-25 wyraża|26-28 swoją|29-30 zgodę|31-33 na|34 równoczesne|35-36 obrady|37-38 nad|39 pokojem|40-41 i|42 zawieszeniem|43-46 broni|47 w|48 Mińsku|49-51 Rząd|52-53 polski|54-55 domaga|56-57 się|58 aby|59 z|60 chwilą|61-63 rozpoczęcia|64-68 pertraktacji|69-70 obustronna|71-72 akcja|73 zaczepna|74-77 była|78-79 przerwana|80-82 Rząd|83-84 polski|85-86 zastrzega|87-88 się|89 przed|90 dyskusją|91-92 zmierzającą|93-96 do|97 wmieszania|98-99 się|100 w|101 sprawy|102-103 wewnętrzne|104 polskie|105-106",
'9388': "Wystawienie|1-4 oddziałów|5-6 ochotniczych|7-8 w|9 sile|10-11 podanej|12-14 tutejszem|15-16 Ew/2|17-19 nrem|20-21 31148/2|22-26 nie|27 może|28 być|29 [..]ie|30-31 zidentyfikowane|32-38 z|39 akcją|40 planowej|41-44 pomocy|45-46 koalicyjnej|47-48 Siła|49 ta|50 dotyczy|51-53 li|54 tylko|55 [..]|56 ochotniczych|57-58 uzupełnień|59 hoc|60-62 na|63 koszt|64 Polski|65 tworzonych|66-69 Należy|70 to|71 zaznaczyć|72-76 Depeszować|77 o|78 wyniku|79-80 przedsięwziętych|81-83 kroków|84-86 kiedy|87 spodziewać|88-92 się|93 proszę|94 że|95 pierwsze|96-97 oddziały|98 będą|99 gotowe|100-103 [..]y|104-105 na|106 [..]u|107-108",
'9389': "Jazda|1-2 bolszewicka|3-4 zajęła|5-6 [Przasnysz]|7-8 w|9 rejonie|10-13 Małkin|14-16 zacięte|17-19 walki|20-22 w|23 centrum|24 w|25 związku|26-28 z|29 nakazanem|30-32 przegrupowaniem|33-36 oddziały|37 nasze|38 opuszczają|39-40 linję|41-42 Bugu|43-44 i|45 wycof[ują]|46 się|47 na|48 zachód|49-50 pomyślne|51-52 dla|53 nas|54 walki|55-57 na|58 Serecie|59-61 i|62 Strypie|63-65",
'9367': "Pracujemy|1-3 [..]|4 w|5 najlepszym|6-9 porozumieniu|10 z|11 generałem|12-13 Weygand|14-20 naogół|21 [..]|22 [..]ejsza|23-25 bolszewicy|26 zaczynają|27-28 się|29 wy[czerp]ać|30-32 i|33 przechodzić|34-35 [mas]owo|36-38 do|39 nas|40-41 przyślijcie|42-46 Pola|47-48 tu|49 natychmiast|50 18-go|51-52 [ślu]b|53-55 jego|56-57 [brat]a|58-59",
'9368P': "Pułkownik|1 Respaldica|2-4 wyjeżdża|5 ze|6 Sztokholmu|7-8 i|9 ma|10 oczekiwać|11 rozkazów|12-13 pilnego|14-15 objęcia|16-18 zastępstwa|19-21 w|22 misji|23 [za]kupów|24-25",
'9368S': "Pułkownik|1 Respaldiza|2-5 jechać|6-7 przez|8 Paryż|9 i|10 oczekiwać|11 rozkazów|12-13 pilnego|14-15 objęcia|16-18 zastępstwa|19-20 w|21 misji|22 [za]kupów|23-24"}
OVERTYPED = {('9388', 12)}            # body group read as 1969, the figure is struck over: counted 'supported', not 'key'
def units(k): return [''.join(TAU[k][int(d)] for d in g) for g in T[k][1:]]
def cls(k, i, u, strict):
    if (k, i) in OVERTYPED: return 'S'
    v = V.get(u)
    if u in K and K[u]['grade'] in 'AB' and not v: return 'E'
    if v:
        t = v['tier']
        if t == 'C': return 'C'
        if t == 'B' and strict: return 'C'
        return 'S'
    if u in K: return 'S'                 # key grade C value that fits here
    return 'U'
def show(u):
    v = V.get(u)
    if v: return '{' + v['value'].split(' ')[0] + ('?' if v['tier'] == 'C' else '') + '}'
    if u in K: return K[u]['value'] + ('' if K[u]['grade'] in 'AB' else '~')
    return '<' + u + '>'
print('CypherSolver key:', R)
for strict in (False, True):
    print('\n== counts' + (' (strict: tier B values left out)' if strict else ''))
    print('text   units: key A/B | +supported | conj | unread || words: key | +supported | +conj | unread')
    TU = [0] * 5; TW = [0] * 5
    for k in W:
        us = units(k); c = [cls(k, i + 1, u, strict) for i, u in enumerate(us)]
        cov = []; wc = {'E': 0, 'S': 0, 'C': 0, 'U': 0}
        for w in W[k].split():
            r = w.rsplit('|', 1)[1].split('-'); a, b = int(r[0]), int(r[-1]); cov += range(a, b + 1)
            wc[max((c[i - 1] for i in range(a, b + 1)), key='ESCU'.index)] += 1
        assert cov == list(range(1, len(us) + 1)), k
        n = len(us); e, s, cc, u = (c.count(x) for x in 'ESCU'); N = sum(wc.values())
        print(f"{k:6} {n:4}: {e} ({e/n:.1%}) | {(e+s)/n:.1%} | {cc} | {u} || {N:3}: {wc['E']/N:.1%} | {(wc['E']+wc['S'])/N:.1%} | {(N-wc['U'])/N:.1%} | {wc['U']}")
        if not strict: print('       ', ' '.join(show(x) for x in us))
if len(sys.argv) > 2 and sys.argv[2] == 'fit':
    sys.path.insert(0, R + '/targets/kodst1920'); sys.dont_write_bytecode = True
    import fit, numpy as np
    lp, cnt = fit.frame_logp()
    AB = np.zeros(10000, bool)
    for u, r in K.items():
        if r['grade'] in 'AB': AB[int(u)] = True
    print('\n== digit orders (fit.py) and random-order control')
    for k in W:
        gs = T[k][1:]; tau, sc, m = fit.search(gs, lp); rg = random.Random(1920)
        nu = max(float(fit.totals([''.join(rg.sample(g, 4)) for g in gs], lp).max()) for _ in range(10))
        real = int(AB[[int(u) for u in units(k)]].sum()); gi = np.array([[int(d) for d in g] for g in gs]); r2 = random.Random(652); hits = []
        for _ in range(2000):
            t = list(range(10)); r2.shuffle(t); t = np.array(t)[gi]; hits.append(int(AB[t[:, 0]*1000 + t[:, 1]*100 + t[:, 2]*10 + t[:, 3]].sum()))
        print(f"{k:6} order {tau} (paper {TAU[k]}, {'same' if tau == TAU[k] else 'DIFFERENT'}) margin {m:.1f} above null {sc-nu:.1f} "
              f"{'PASS' if len(gs) >= 8 and m >= 12 and sc-nu >= 15 else 'FAIL'}; key A/B hits {real}, random max {max(hits)}, >= real {sum(h >= real for h in hits)}/2000")
