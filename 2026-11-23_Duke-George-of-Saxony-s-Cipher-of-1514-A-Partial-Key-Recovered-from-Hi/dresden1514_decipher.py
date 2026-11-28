#!/usr/bin/env python3
"""Partial decipherment of Duke George of Saxony's 1514 letter cipher
(SächsHStA Dresden, 10024 Loc. 08183/02).

Usage:  python3 dresden1514_decipher.py Dresden1514_cipher_transcription_v1.txt [--dict]

Applies the provisional key (version 1) to the coded transcription. Unassigned glyphs print as '·'.
Two codes have two possible values that are not yet separated in the older transcriptions:
  m = d or u (two similar m-glyphs);  G = e or v (two similar theta-glyphs).
Without --dict they are printed as [d/u] and [e/v]. With --dict (requires `pip install wordfreq`)
the value that yields a German dictionary word is chosen, which is how the readings in the paper
were produced. A lone 'd' (round d) is printed as 'und'; 'ii' is one glyph (b).

M. V. Prizmic, November 2026. Licence CC BY 4.0.
"""
import sys, re, itertools

KEY = {
 'A':'d','Q':'a','q':'a','g':'a','o':'a','L':'a','h':'a','c':'a','d':'a',
 '^':'k','+':'b','i':'b','C':'c','n':'c',
 '8':'e','w':'e','D':'e','J':'e','v':'e',
 'x':'g','I':'g','3':'h','y':'h','7':'i','P':'l','R':'l','O':'m',
 's':'n','j':'n','T':'n','p':'n','S':'o','U':'o','H':'r','X':'r',
 'V':'s','%':'s','k':'s','*':'t','z':'t','N':'t','t':'u','Z':'u','M':'u',
 'W':'w','2':'y',
}
AMB = {'m': 'du', 'G': 'ev'}

def norm(w):
    w = w.lower().replace('ey','ei').replace('dt','t').replace('th','t').replace('y','i').replace('v','u').replace('w','u')
    w = re.sub(r'(.)\1', r'\1', w)
    return w.replace('ck','k').replace('cz','z').replace('tz','z')

VOCAB = None
def load_vocab():
    from wordfreq import top_n_list
    v = {norm(w) for w in top_n_list('de', 120000) if w.isalpha()}
    v |= {norm(w) for w in ('ir ewer unser uns seyt nit sollen gelt geldt solch bedacht gemelten bestimbten '
           'darumb bey sey haben wir euch dem den dye ane schirst eilendst mocht moge erlangen verandert gestalt '
           'geschickt gulden halbe solche kriegsvolck leger solde furderlichst nichtsdestominder').split()}
    return v

def dec_token(t, use_dict):
    if t == 'd':
        return 'und'
    t = t.replace('ii', 'i')
    pos = [i for i, ch in enumerate(t) if ch in AMB]
    if not pos:
        return ''.join(KEY.get(ch, '·') for ch in t)
    if not use_dict:
        return ''.join('[' + '/'.join(AMB[ch]) + ']' if ch in AMB else KEY.get(ch, '·') for ch in t)
    best = None
    for combo in itertools.product(*[AMB[t[i]] for i in pos]):
        out = ''.join(combo[pos.index(i)] if i in pos else KEY.get(ch, '·') for i, ch in enumerate(t))
        ok = '·' not in out and norm(out) in VOCAB
        if best is None or (ok and not best[1]):
            best = (out, ok)
    return best[0]

def main():
    global VOCAB
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    use_dict = '--dict' in sys.argv
    if use_dict:
        VOCAB = load_vocab()
    for line in open(args[0], encoding='utf-8'):
        if line.startswith('##'):
            print('\n' + line.strip()); continue
        if line.startswith('#') or ':' not in line:
            continue
        label, body = line.split(':', 1)
        print(label, ' '.join('/' if t == '|' else dec_token(t, use_dict) for t in body.split()))

if __name__ == '__main__':
    main()
