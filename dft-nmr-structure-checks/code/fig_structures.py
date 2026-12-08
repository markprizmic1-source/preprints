"""Figure 2: the published drawing of phaeocauline H (ref. [7]) and the two low-energy bridgehead isomers, on the
published layout with full carbon numbering. Panel (a) uses the wedges of the published drawing; (b) changes the
C5-C1 bond to a wedge (isomer B, the revised structure); (c) additionally inverts C-4 (isomer A). Each panel's CIP
labels and identity (A/B or enantiomer) are derived by RDKit from the drawn molblock and printed.
Run from this folder (needs job_bicLE.json)."""
import io, json
from rdkit import Chem
from rdkit.Chem import rdCIPLabeler
from rdkit.Chem.Draw import rdMolDraw2D
from PIL import Image, ImageDraw, ImageFont
import fig1_drawing as F

def mol(s10, s5, s14):
    B = F.BONDS
    F.BONDS = [(a, b, o, (s14 if (a, b) == ('C4', 'C14') else s)) for a, b, o, s in B]
    m = Chem.MolFromMolBlock(F.molblock(s10, s5), removeHs=False)
    F.BONDS = B
    return m

panels = [('(a) As drawn in ref. [7]', 6, 6, 1), ('(b) C5-C1 bond as wedge', 6, 1, 1), ('(c) As (b), C-4 inverted', 6, 1, 6)]
imgs = []
for title, s10, s5, s14 in panels:
    m = mol(s10, s5, s14)
    rdCIPLabeler.AssignCIPLabels(m)
    cip = {F.names[a.GetIdx()]: a.GetProp('_CIPCode') for a in m.GetAtoms() if a.HasProp('_CIPCode')}
    smi = Chem.MolToSmiles(m)
    ident = {'ent-B': 'B (revised bridgeheads)', 'B': 'B (revised bridgeheads)', 'ent-A': 'A (revised bridgeheads, C-4 inverted)', 'A': 'A (revised bridgeheads, C-4 inverted)'}.get(F.known.get(smi), 'strained, as published')
    print(title, cip, ident)
    Chem.ReapplyMolBlockWedging(m)
    for a in m.GetAtoms():
        n = F.names[a.GetIdx()]
        if n.startswith('C'):
            a.SetProp('atomNote', n[1:])
    d = rdMolDraw2D.MolDraw2DCairo(930, 840)
    o = d.drawOptions(); o.annotationFontScale = 0.75; o.bondLineWidth = 3; o.fixedFontSize = 32
    o.legendFontSize = 38
    d.DrawMolecule(m, legend=f"{title}\n(4{cip['C4']},5{cip['C5']},10{cip['C10']}): {ident}")
    d.FinishDrawing()
    imgs.append(Image.open(io.BytesIO(d.GetDrawingText())))
W = sum(i.width for i in imgs); H = max(i.height for i in imgs)
out = Image.new('RGB', (W, H), 'white')
x = 0
for i in imgs:
    out.paste(i, (x, 0)); x += i.width
out.save('../fig_drawing.png', dpi=(300, 300))
