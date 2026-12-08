"""Boltzmann-weighted TDA-B3LYP ECD of phaeocauline H isomer B (GFN2-xTB weights), sign-calibrated on (1R,4R)-camphor.
Computed for (4S,5R,10R) coordinates; the enantiomer (4R,5S,10S) is the mirror image. Writes ecd_boltz.txt and fig_ecd.pdf/png."""
import json, os, sys, numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
name, lab = 'phaeoH_bicLE', 'bicLE_B_4S_5R_10R'; SIG = 0.3
SUF = ('_' + os.environ['BASIS']) if os.environ.get('BASIS') else ''
r = json.load(open(f'runs/{name}/{lab}.json'))
E = np.array([c['e_gfn2'] for c in r['confs']]) * 627.509; w = np.exp(-(E - E.min()) / 0.5925); w /= w.sum()
confs = [ci for ci in range(len(r['confs'])) if os.path.exists(f'runs/{name}_ecd/{lab}_c{ci}{SUF}.json')]
wc = w[confs] / w[confs].sum()
def spec(d, x_nm):
    e = 1239.84193 / x_nm; Ei = np.array(d['eV']); Ri = -np.array(d['R'])   # calibrated sign
    return (Ei[None, :] * Ri[None, :] * np.exp(-((e[:, None] - Ei[None, :]) / SIG) ** 2)).sum(1)
x = np.linspace(190, 380, 600); out = []
S = {ci: spec(json.load(open(f'runs/{name}_ecd/{lab}_c{ci}{SUF}.json')), x) for ci in confs}
tot = sum(wc[k] * S[ci] for k, ci in enumerate(confs))
at = lambda y, nm: float(np.interp(nm, x, y))
out.append(f'# conformers {confs}, GFN2 weights (all) {np.round(w,3).tolist()}, renormalized {np.round(wc,3).tolist()} (covering {100*w[confs].sum():.1f}% of the population)')
for k, ci in enumerate(confs):
    out.append(f'c{ci} (4S,5R,10R): 236 nm {at(S[ci],236):+.4f}  303 nm {at(S[ci],303):+.4f}')
out.append(f'Boltzmann (4S,5R,10R): 236 nm {at(tot,236):+.4f}  303 nm {at(tot,303):+.4f}')
out.append(f'Boltzmann (4R,5S,10S): 236 nm {-at(tot,236):+.4f}  303 nm {-at(tot,303):+.4f}   [experiment: 236 (+5.10), 303 (+3.42)]')
N = np.abs(tot).max(); out.append(f'plotted (normalized to max |sum| over 190-380 nm), (4R,5S,10S): 236 nm {-at(tot,236)/N:+.3f}  303 nm {-at(tot,303)/N:+.3f}; ratio 303/236 {at(tot,303)/at(tot,236):.3f} (experiment {3.42/5.10:.3f})')
print('\n'.join(out)); open(f'ecd_boltz{SUF}.txt', 'w').write('\n'.join(out) + '\n')
fig, ax = plt.subplots(figsize=(5.2, 3.2))
for k, ci in enumerate(confs): ax.plot(x, -wc[k] * S[ci] / np.abs(tot).max(), lw=0.8, ls='--', label=f'conformer {ci+1} (weight {wc[k]:.2f})')
ax.plot(x, -tot / np.abs(tot).max(), 'k', lw=1.6, label='Boltzmann, (4R,5S,10S)')
for nm, v in ((236, 5.10), (303, 3.42)): ax.annotate('', xy=(nm, (-at(tot,236)/N) * v / 5.10), xytext=(nm, 0), arrowprops=dict(arrowstyle='->', color='tab:red', lw=1.5))
ax.plot([], [], color='tab:red', label='experiment (MeCN), band maxima [7], scaled to the computed 236 nm value')
ax.axhline(0, color='0.6', lw=0.6); ax.set_xlabel('wavelength (nm)'); ax.set_ylabel('$\\Delta\\varepsilon$ (normalized)')
ax.set_xlim(190, 380); ax.legend(fontsize=7, frameon=False); fig.tight_layout()
fig.savefig(f'fig_ecd{SUF}.pdf'); fig.savefig(f'fig_ecd{SUF}.png', dpi=150)
