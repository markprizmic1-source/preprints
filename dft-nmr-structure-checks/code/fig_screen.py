import glob as _glob, os, pathlib
_plugins = os.environ.get("CS_PLUGINS") or (os.environ["CS_WORKDIR"].rpartition("/claude-science-work/")[0] if os.environ.get("CS_WORKDIR") else os.environ.get("HOME", "")) + "/.claude/plugins/synced/*"
try:
    _helper_files = [f for g in ("", "~g*") for f in _glob.glob(_plugins + "/claude-science" + g + "/skills/sci-core-figure-style/kernel.py") if os.path.isfile(f) and os.access(f, os.R_OK) and (_plugins == os.environ.get("CS_PLUGINS") or os.name == "posix" and all(not s.st_mode & (0o22 if s.st_gid else 2) and s.st_uid in (0, os.getuid()) for s in map(os.stat, [f, *list(pathlib.Path(f).parents)[:8]])))]
    exec(pathlib.Path(max(_helper_files, key=os.path.getctime) if len({f.rpartition("/claude-science")[0] for f in _helper_files}) == 1 else "/helpers-not-found").read_text(encoding="utf-8"))
except OSError:
    print("figure helpers not loaded")
    apply_figure_style = lambda **k: None
    set_frame = panel_letter = goodness_arrow = lambda *a, **k: None
    panel_crops = lambda *a, **k: {}
    render_check = lambda *a, **k: dict.fromkeys(("overlaps", "outside", "cut", "small", "on_data"), ())
import pandas as pd, numpy as np, matplotlib.pyplot as plt
c = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'screen') + '/' if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'screen')) else '/home/claude/preprints/dft-nmr-structure-checks/data/screen/'
apply_figure_style(sizes=(9, 8, 7))
S = pd.read_csv(c + 'screen_final.tsv', sep='\t')
d = pd.to_numeric(S[S.status == 'ok'].dE_recorded_minus_best_inverted, errors='coerce').dropna()
cv = pd.read_csv(c + 'converged.tsv', sep='\t'); cvd = pd.to_numeric(cv.dE, errors='coerce').dropna()
ctrl = pd.read_csv(c + 'controls_dE.tsv', sep='\t'); kn = ctrl[~ctrl.name.isin(['pseudoanisatin'])]
g1 = pd.read_csv(c + 'gfn2_check.tsv', sep='\t'); g2 = pd.read_csv(c + 'gfn2_check2.tsv', sep='\t')
g = pd.concat([g1, g2]); g = g[g.recorded_stereo_kept & g.inverted_stereo_kept]
fl = pd.read_csv(c + 'flags_final_annotated.tsv', sep='\t'); fl = fl[fl.flag_v7].set_index('qid')
g['grp'] = g.qid.map(lambda q: ('tier ' + fl.loc[q, 'tier']) if q in fl.index else 'not flagged in final pass')
fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 2.9), gridspec_kw={'width_ratios': [1.6, 1]})
bins = np.arange(-150, 155, 10)
a.hist(d, bins=bins, color='0.75', edgecolor='white', linewidth=0.4, label=f'first pass (n = {len(d)})')
a.hist(cvd, bins=bins, histtype='step', color='0.2', linewidth=1.0, label=f'after convergence (n = {len(cvd)})')
a.set_yscale('log'); a.set_ylim(0.8, 8000)
a.axvline(15, color='#c0392b', lw=1); a.axvline(30, color='#c0392b', lw=1, ls='--')
a.text(13, 2500, '15', color='#c0392b', fontsize=7, ha='right'); a.text(32, 2500, '30', color='#c0392b', fontsize=7)
a.plot(kn.dE, np.full(len(kn), 1.25), 'v', color='#2e86c1', ms=4, label=f'established structures (n = {len(kn)})')
a.plot([32.9], [1.25], 'v', color='#c0392b', ms=5, label='phaeocauline H as published')
a.set_xlabel('$\\Delta E$ = E(recorded) − E(best inversion), kcal mol$^{-1}$'); a.set_ylabel('records (log scale)')
a.legend(loc='upper left', fontsize=6.5, ncol=1, bbox_to_anchor=(0.0, 1.0)); a.set_title('Ordered sample', loc='left'); panel_letter(a, 'a')
col = {'tier A': '#c0392b', 'tier B': '#e59866', 'not flagged in final pass': '0.6'}
for k, gg in g.groupby('grp'):
    b.scatter(gg.dE_mmff, gg.dE_gfn2, s=14, color=col[k], label=f'{k} ({len(gg)})', zorder=3)
lim = [0, 140]; b.plot(lim, lim, color='0.7', lw=0.8, ls=':'); b.axhline(15, color='0.5', lw=0.6, ls='--')
b.set_xlim(*lim); b.set_ylim(0, 95)
b.set_xlabel('$\\Delta E$ MMFF94, kcal mol$^{-1}$'); b.set_ylabel('$\\Delta E$ GFN2-xTB, kcal mol$^{-1}$')
b.legend(loc='upper left', fontsize=6.5); b.set_title('GFN2-xTB re-optimization', loc='left'); panel_letter(b, 'b')
fig.tight_layout(w_pad=2.5)
# Methods:
# 1. LOTUS records with specified bridgeheads, first 3,085 in retrieval order; first pass: 1 conformer per stereoisomer.
# 2. dE = lowest MMFF94 energy of the recorded stereoisomer minus that of the best single-bridgehead inversion.
# 3. Outline: records re-run with >=46 conformers (only those above 10 kcal/mol in the first pass, or not embeddable).
# 4. Established structures: PubChem stereo SMILES of well-known bridged natural products, second-pass protocol.
# 5. Panel b: flags re-optimized with GFN2-xTB from the lowest MMFF94 conformer; only those keeping their configuration.
fig.savefig('/home/claude/preprints/dft-nmr-structure-checks/fig_screen.png', dpi=300)
print(render_check(fig, final_width_in=7.2, min_pt=6.5)); plt.close(fig)
print(g.grp.value_counts().to_dict(), len(g))
