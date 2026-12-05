"""ECD of isomer A (main conformer) vs B (main conformer), same protocol as ecd_boltz.py; printed for the enantiomers
in the frame of the revised structure: A (4S,5S,10S), B (4R,5S,10S). Normalized to the largest |value| of each spectrum."""
import json, numpy as np
SIG = 0.3
def spec(d, x):
    e = 1239.84193 / x; Ei = np.array(d['eV']); Ri = -np.array(d['R'])
    return (Ei[None, :] * Ri[None, :] * np.exp(-((e[:, None] - Ei[None, :]) / SIG) ** 2)).sum(1)
x = np.linspace(190, 380, 600)
for tag, f in (('A (4S,5S,10S)', 'runs/phaeoH_bicLE_ecd/bicLE_A_4R_5R_10R_c0.json'), ('B (4R,5S,10S)', 'runs/phaeoH_bicLE_ecd/bicLE_B_4S_5R_10R_c0.json')):
    d = json.load(open(f)); y = -spec(d, x); y /= np.abs(y).max()
    nm = np.array(d['nm']); R = -np.array(d['R'])   # calibrated, file frame
    print(f"{tag}: 236 nm {np.interp(236, x, y):+.2f}  303 nm {np.interp(303, x, y):+.2f};  n-pi* states 300-340 nm rotatory strengths (revised frame): {np.round(-R[(nm>295)&(nm<345)],4).tolist()}")
