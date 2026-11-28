"""Decipher the six cipher passages of LAV NRW W 004 (Manuskripte VI) Nr. 52
(Wilhelm von Fürstenberg to Jobst Edmund von Brabeck, Vienna, 10 July 1659).
Two-letter periodic (Bellaso/Vigenère-type) key 'BI' over the 24-letter alphabet
abcdefghiklmnopqrstuwxyz, restarted at each passage:
odd positions: plain = cipher - 1; even positions: plain = cipher - 8.
v2 (20 Nov 2026): ciphertext re-read on the 400 dpi LAV NRW scans (Auftrag 5292).
Letters are given exactly as written; no editorial substitutions.
Author: Mark Vladimir Prizmic, 2026. Licence: CC BY 4.0."""
import collections
A = 'abcdefghiklmnopqrstuwxyz'
PASSAGES = {
 'I':   'bysifbkmfwundxnrunenpcuropfwwnsbuiomfw',
 'II':  'tnkwxxsctxdifbbawxoosiollopauiwbkwtlsrqckbhnhncnoqbtunoeptmn',
 # III: [d] = letter struck through by the writer, with d written above it.
 'III': 'qakwdnqbbdsbcnspk' + 'd' + 'tzwxcysrolfytbkciicrudsdtbfwunockinysxtntronwtmilxomkckxon',
 'IV':  'exdcpakbciuh',
 'V':   'ennafofafwunodpwmromfwtywawnsbqapliwfbkncnoqwwenscsnklibeimnsbwkfaxnynmno',
 'VI':  'btmntrtcinwckwdxobktkxtndafcproobdpafuqakwdrqrtwwtmibmkndcblpwerurpwflpwdtwmkafcxxsmfw',
}
def decipher(ct, key='bi'):
    return ''.join(A[(A.index(c) - A.index(key[i % len(key)])) % 24] for i, c in enumerate(ct))
def ic(t):
    c = collections.Counter(t); n = len(t)
    return sum(v * (v - 1) for v in c.values()) / (n * (n - 1))
if __name__ == '__main__':
    for k, ct in PASSAGES.items():
        print(k, decipher(ct))
    allc = ''.join(PASSAGES.values())
    odd = ''.join(p[0::2] for p in PASSAGES.values()); even = ''.join(p[1::2] for p in PASSAGES.values())
    print('letters', len(allc), 'IC all %.4f odd %.4f even %.4f' % (ic(allc), ic(odd), ic(even)))
