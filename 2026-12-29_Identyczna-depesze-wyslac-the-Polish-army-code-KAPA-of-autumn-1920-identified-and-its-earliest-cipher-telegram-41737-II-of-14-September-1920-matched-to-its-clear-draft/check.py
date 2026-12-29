"""check.py - recompute every count in the paper on telegram 41737/II (KAPA code).
Run: python3 check.py   (Python 3, standard library only; reads transcriptions.txt)"""
import random, statistics, collections
random.seed(1920)

SHEETS = {}; cur = None
for line in open('transcriptions.txt', encoding='utf-8'):
    if line.startswith('@'):
        cur = line[1:].split()[0]; SHEETS[cur] = []
    elif cur and line.strip() and not line.startswith('#'):
        SHEETS[cur] += line.split()
# one copy of each sheet (8972b and 6262b are second copies of 8972a and 6262a)
MAIN = ['8971','8972a','8973','8974a','8980','8981','8982','6260','6261','6262a','6263','41737']

def units(digits, off=0):
    return [digits[i:i+3] for i in range(off, len(digits)-2, 3)]

def sheet_units(k, off=0):
    return [u for u in units(''.join(SHEETS[k]), off) if '?' not in u]

T = ''.join(SHEETS['41737'])
U = units(T)
print('41737: groups', len(SHEETS['41737']), '| digits', len(T), '| units', len(U), '| fill digits', len(T) - 3*len(U))
print('41737: different units', len(set(U)))
rep = {u: [i for i, x in enumerate(U) if x == u] for u in set(U)}
rep = {u: p for u, p in rep.items() if len(p) > 1}
print('41737: units used more than once:', len(rep))
for u, p in sorted(rep.items(), key=lambda x: x[1]):
    print('   ', u, p)

# repeated runs of two or more consecutive units inside 41737
print('41737: repeated runs of two or more units')
for i in range(len(U)-1):
    for j in range(i+1, len(U)-1):
        if U[i:i+2] == U[j:j+2] and not (i > 0 and U[i-1] == U[j-1]):
            n = 2
            while j+n < len(U) and U[i+n] == U[j+n]: n += 1
            print('    length', n, 'at', i, 'and', j, ':', ' '.join(U[i:i+n]))

DRAFT = ('Meldować natychmiast telegraficznie i szyfrowo datę i godzinę odbioru niniejszego szyfrogramu, '
         'nazwisko oficera deszyfrującego oraz ile czasu zajęło deszyfrowanie. Identyczną depeszę wysłać do '
         'podległych jednostek które otrzymały kod "KAPA". Przesłać jaknajprędzej wykaz dowództw posiadających kod "KAPA"')
nl = sum(ch.isalpha() for ch in DRAFT)
print('Draft: words', len(DRAFT.split()), '| letters', nl, '| letters per unit %.2f' % (nl/len(U)))

# the whole set
tot = sum(len(sheet_units(k)) for k in MAIN)
diff = len(set(u for k in MAIN for u in sheet_units(k)))
print('Set: sheets', len(MAIN), '| units', tot, '| different', diff)

# 41737 against the vocabulary of the other eleven
others = [k for k in MAIN if k != '41737']
OU = [u for k in others for u in sheet_units(k)]
V = set(OU)
print('Other eleven: units', len(OU), '| different', len(V))
def score(seq): return sum(1 for u in seq if u in V)
real = score(U)
for off in (0, 1, 2):
    print('   cut offset', off, ': units of 41737 found elsewhere =', score(units(T, off)), 'of', len(units(T, off)))
null = []
for _ in range(2000):
    d = list(T); random.shuffle(d); null.append(score(units(''.join(d))))
m, sd = statistics.mean(null), statistics.pstdev(null)
print('   shuffled digits (2000): mean %.1f sd %.1f max %d; z = %.1f' % (m, sd, max(null), (real-m)/sd))

# coverage: share of the other sheets' units whose value occurs in 41737
S41 = set(U)
cov = sum(1 for u in OU if u in S41)
print('Coverage: %d of %d units on the other eleven sheets (%.1f%%) have a value that occurs in 41737' % (cov, len(OU), 100*cov/len(OU)))

# firm values: places in 41737 and counts on the other sheets
FIRM = [('405','wy'),('020','sła'),('395','ć'),('749','prze'),('913','do'),('673','i'),('232','szyfr'),('998','ow')]
C = collections.Counter(OU)
print('Firm values: unit, value, places in 41737, occurrences on the other eleven')
for u, v in FIRM:
    print('   ', u, v, [i for i, x in enumerate(U) if x == u], C[u])
for pair in [('749','020'), ('405','020'), ('020','395'), ('232','998')]:
    hits = [k for k in others if any(a==pair[0] and b==pair[1] for a,b in zip(sheet_units(k), sheet_units(k)[1:]))]
    print('   pair', ' '.join(pair), 'elsewhere in:', ', '.join(hits) or 'none')
