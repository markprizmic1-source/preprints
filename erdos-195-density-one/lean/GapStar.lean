/-
  Erdős #195, session 28, agent lean-1.  Theorem G* of s28/gap-1/NOTES.md: condition (A) of the gap
  theorem is replaced by "good" gap points.  Core Lean 4.14.0; imports GapTheorem.lean only.
-/
import GapTheorem
open Classical

namespace Gap

/-- K is good for S: (i) S ∩ (K,2K) = ∅; (ii) no 3AP s1 < s2 < s3 = 2 s2 − s1 in S with
    s1 ≤ K < s2 and s2 − 2 s1 ≤ K. -/
def Good (S : Int → Prop) (K : Int) : Prop :=
  GapAt S K ∧ ∀ s1 s2, S s1 → S s2 → S (2*s2 - s1) → s1 ≤ K → K < s2 → ¬ s2 - 2*s1 ≤ K

theorem exists_pt (p : Int → Prop) (G : ∀ N : Int, ∃ K, N ≤ K ∧ p K) :
    ∃ gap : Int → Int, (∀ y, y ≤ gap y) ∧ (∀ y, p (gap y)) ∧
      (∀ x y, x ≤ gap y → gap x ≤ gap y) := by
  have h : ∀ y, ∃ K, y ≤ K ∧ p K ∧ ∀ K', y ≤ K' → p K' → K ≤ K' := fun y => least_int _ y (G y)
  refine ⟨fun y => Classical.choose (h y), fun y => (Classical.choose_spec (h y)).1,
    fun y => (Classical.choose_spec (h y)).2.1, fun x y hxy => ?_⟩
  exact (Classical.choose_spec (h x)).2.2 _ hxy (Classical.choose_spec (h y)).2.1

/-- second neighbours at a node lie in the same child -/
theorem split_split {k x y z} (h1 : split k x y) (h2 : split k y z) :
    cls (k+1) x = cls (k+1) z := by
  refine (cls_succ k _ _).2 ⟨h1.1.trans h2.1, ?_⟩
  rw [h2.2, h1.2]; simp

/-- The negative block has no monotone 3AP whose last term is the smallest in absolute value. -/
theorem no_rev {P A : Int → Prop} {E gap k a b c} (s1 : split k a b) (s2 : split k b c)
    (h1 : ltN P E (lowP P A gap) a b) (h2 : ltN P E (lowP P A gap) b c) (hz : -c < -a) : False := by
  have hcN : Compat (lwN P (lowP P A gap)) := compat_low P _
  have y1 := dig_lt hcN s1 h1
  have y2 := dig_lt hcN s2 h2
  have hac := split_split s1 s2
  rcases y1 with y1 | y1
  · rcases y2 with y2 | y2
    · exact y2.1 (not_split_pref s1 y1.1)
    · apply y2.2
      rcases y1.2 with h | h
      · left; rw [← hac]; exact h
      · by_cases hm : meets P (k+1) (cls (k+1) c)
        · exact Or.inl hm
        · right
          obtain ⟨j, y, hy, j1, j2, j3, j4⟩ := h
          have hjk : j ≤ k := by
            apply Classical.byContradiction; intro hc
            apply hm; rw [← hac]; exact meets_mono (by omega) j1
          have e1 : cls (j+1) a = cls (j+1) c := cls_mono (by omega) hac
          have e0 : cls j a = cls j c := cls_mono (by omega) hac
          exact ⟨j, y, hy, e0 ▸ j1, e1 ▸ j2, j3.trans e0, by omega⟩
  · rcases y2 with y2 | y2
    · exact y1.2 y2.2
    · exact split_pref_not s1 y1.1 y2.1

/-- If b < c in the negative block and the next term d does not precede c, then a threshold
    separates b from d. -/
theorem fwd {P A : Int → Prop} {E gap k b c d} (s2 : split k b c) (s3 : split k c d)
    (h1 : ltN P E (lowP P A gap) b c) (h2 : ¬ ltN P E (lowP P A gap) d c) :
    ∃ j y0, j ≤ k ∧ A y0 ∧ cls j y0 = cls j b ∧ -b ≤ gap y0 ∧
      ∀ y1, A y1 → cls j y1 = cls j b → gap y1 < -d := by
  have hcN : Compat (lwN P (lowP P A gap)) := compat_low P _
  have hbd := split_split s2 s3
  rcases dig_lt hcN s2 h1 with y | y
  · have hpc := not_split_pref s2 y.1
    have hnl : ¬ lwN P (lowP P A gap) k d := fun h => h2 ((ord_dig hcN s3 hpc).1 h)
    have hm : ¬ meets P (k+1) (cls (k+1) d) := fun h => hnl (Or.inl h)
    rcases y.2 with h | h
    · exfalso; apply hm; rw [← hbd]; exact h
    · obtain ⟨j, y0, hy, j1, j2, j3, j4⟩ := h
      have hjk : j ≤ k := by
        apply Classical.byContradiction; intro hc
        apply hm; rw [← hbd]; exact meets_mono (by omega) j1
      have e1 : cls (j+1) b = cls (j+1) d := cls_mono (by omega) hbd
      have e0 : cls j b = cls j d := cls_mono (by omega) hbd
      refine ⟨j, y0, hjk, hy, j3, j4, ?_⟩
      intro y1 hy1 hcl
      apply Classical.byContradiction; intro hc
      exact hnl (Or.inr ⟨j, y1, hy1, e0 ▸ j1, e1 ▸ j2, hcl.trans e0, by omega⟩)
  · exact absurd ((ord_dig hcN (split_symm s3)
      (not_split_pref s3 (split_pref_not s2 y.1))).2 y.2) h2

theorem stepS {S : Int → Prop} {gap : Int → Int}
    (g1 : ∀ y, y ≤ gap y) (gg : ∀ y, Good S (gap y)) (g3 : ∀ x y, x ≤ gap y → gap x ≤ gap y)
    {P lt E M K} (I : Inv S P lt E M K) (hG : Good S K) :
    ∃ P' lt' E' M' K', (Inv S P' lt' E' M' K' ∧ Good S K') ∧ M + 1 ≤ M' ∧ (∀ x, 0 ≤ x → x ≤ M+1 → P' x) ∧
      (∀ x, P x → P' x) ∧ (∀ x y, lt x y → lt' x y) ∧ (∀ x y, lt' x y → P y → lt x y) := by
  have g2 : ∀ y, GapAt S (gap y) := fun y => (gg y).1
  have hM := I.M0
  have hK := I.MK
  have Plo : ∀ x, P x → -K ≤ x := by
    intro x hx
    by_cases h : x < 0
    · have := ((I.neg x h).1 hx).2; omega
    · omega
  obtain ⟨D, hD⟩ := old_bounded (P := P) (M := M) (K := K) (fun x hx => ⟨Plo x hx, I.le x hx⟩)
  obtain ⟨L, hL⟩ := Cl_bounded (P := P) (E := E) (gap := gap) (M := M) (K := K) hM (by omega) g1 g3 D hD
  -- new data
  let A : Int → Prop := Cl P E gap M K
  obtain ⟨M', hM'K, hM'1, hAM⟩ : ∃ M' : Int, K ≤ M' ∧ M + 1 ≤ M' ∧ ∀ x, A x → x ≤ M' := by
    refine ⟨M + 1 + K + L.natAbs, by omega, by omega, ?_⟩
    intro x hx; have := hL x hx; omega
  obtain ⟨K', hKK, hGK'⟩ : ∃ K' : Int, 2*M' ≤ K' ∧ Good S K' := ⟨gap (2*M'), g1 _, gg _⟩
  have gK' : GapAt S K' := hGK'.1
  let low : Int → Prop := lowP P A gap
  have hcN : Compat (lwN P low) := compat_low P low
  let lB := ltB P E
  let lN := ltN P E low
  let Q : Int → Prop := fun x => P x ∨ A x ∨ (x < 0 ∧ S (-x) ∧ -x ≤ K')
  let lt' := ext P Q lt lB lN
  let E' : Nat → Int → Bool := fun k r => if old P k r then E k r else !(pe P E k r)
  have P_A : ∀ x, P x → 0 ≤ x → A x := fun x hx h0 => Cl.seed x h0 (by have := I.le x hx; omega)
  have Q_A : ∀ x, Q x → 0 ≤ x → A x := by
    intro x hx h0
    rcases hx with h | h | h
    · exact P_A x h h0
    · exact h
    · omega
  have Q_neg : ∀ x, x < 0 → (Q x ↔ S (-x) ∧ -x ≤ K') := by
    intro x hx
    constructor
    · intro h
      rcases h with h | h | h
      · have := (I.neg x hx).1 h; exact ⟨this.1, by omega⟩
      · have := Cl.nonneg h; omega
      · exact h.2
    · intro h; exact Or.inr (Or.inr ⟨hx, h⟩)
  have m0 : ∀ x, meets P 0 (cls 0 x) := fun x => ⟨0, I.zero, cls_zero _ _⟩
  -- order facts for the new blocks
  have PQ : ∀ x, P x → Q x := fun x h => Or.inl h
  have toP : ∀ x y, lt' x y → P y → P x ∧ lt x y := by
    intro x y h hy
    rcases h with h | h | h | h | h
    · exact ⟨h.1, h.2.2⟩
    · exact absurd hy h.2.1
    · exact absurd hy h.2.1
    · exact absurd hy h.2.1
    · exact absurd hy h.2.1
  have toN : ∀ x y, lt' x y → ¬ P x → x < 0 → ¬ P y ∧ y < 0 ∧ lN x y := by
    intro x y h hx h0
    rcases h with h | h | h | h | h
    · exact absurd h.1 hx
    · exact absurd h.1 hx
    · omega
    · omega
    · exact ⟨h.2.1, h.2.2.2.2.2.1, h.2.2.2.2.2.2⟩
  have toB : ∀ x y, lt' x y → ¬ P x → 0 ≤ y → ¬ P y ∧ 0 ≤ x ∧ lB x y := by
    intro x y h hx h0
    rcases h with h | h | h | h | h
    · exact absurd h.1 hx
    · exact absurd h.1 hx
    · omega
    · exact ⟨h.2.1, h.2.2.2.2.1, h.2.2.2.2.2.2⟩
    · omega
  have dom' : ∀ x y, lt' x y → Q x ∧ Q y := by
    intro x y h
    rcases h with h | h | h | h | h
    · exact ⟨PQ _ h.1, PQ _ h.2.1⟩
    · exact ⟨PQ _ h.1, h.2.2⟩
    · exact ⟨h.2.2.1, h.2.2.2.1⟩
    · exact ⟨h.2.2.1, h.2.2.2.1⟩
    · exact ⟨h.2.2.1, h.2.2.2.1⟩
  have irr' : ∀ x, ¬ lt' x x := by
    intro x h
    by_cases hx : P x
    · exact I.irr x (toP x x h hx).2
    · by_cases h0 : x < 0
      · exact lex_irr _ x (toN x x h hx h0).2.2
      · exact lex_irr _ x (toB x x h hx (by omega)).2.2
  have mkB : ∀ x y, ¬ P x → ¬ P y → Q x → Q y → 0 ≤ x → 0 ≤ y → lB x y → lt' x y :=
    fun x y a b c d e f g => Or.inr (Or.inr (Or.inr (Or.inl ⟨a, b, c, d, e, f, g⟩)))
  have mkN : ∀ x y, ¬ P x → ¬ P y → Q x → Q y → x < 0 → y < 0 → lN x y → lt' x y :=
    fun x y a b c d e f g => Or.inr (Or.inr (Or.inr (Or.inr ⟨a, b, c, d, e, f, g⟩)))
  have trans' : ∀ x y z, lt' x y → lt' y z → lt' x z := by
    intro x y z h1 h2
    have qx := (dom' _ _ h1).1
    have qz := (dom' _ _ h2).2
    by_cases hz : P z
    · have a := toP _ _ h2 hz
      have b := toP _ _ h1 a.1
      exact Or.inl ⟨b.1, hz, I.trans _ _ _ b.2 a.2⟩
    · by_cases hx : P x
      · exact Or.inr (Or.inl ⟨hx, hz, qz⟩)
      · by_cases hz0 : 0 ≤ z
        · have hy : ¬ P y := fun h => hx (toP _ _ h1 h).1
          have a := toB _ _ h2 hy hz0
          have b := toB _ _ h1 hx a.2.1
          exact mkB _ _ hx hz qx qz b.2.1 hz0 (lex_trans _ b.2.2 a.2.2)
        · by_cases hx0 : 0 ≤ x
          · exact Or.inr (Or.inr (Or.inl ⟨hx, hz, qx, qz, hx0, by omega⟩))
          · have a := toN _ _ h1 hx (by omega)
            have b := toN _ _ h2 a.1 a.2.1
            exact mkN _ _ hx hz qx qz (by omega) (by omega) (lex_trans _ a.2.2 b.2.2)
  have total' : ∀ x y, Q x → Q y → x ≠ y → lt' x y ∨ lt' y x := by
    intro x y qx qy hne
    by_cases hx : P x
    · by_cases hy : P y
      · rcases I.total x y hx hy hne with h | h
        · exact Or.inl (Or.inl ⟨hx, hy, h⟩)
        · exact Or.inr (Or.inl ⟨hy, hx, h⟩)
      · exact Or.inl (Or.inr (Or.inl ⟨hx, hy, qy⟩))
    · by_cases hy : P y
      · exact Or.inr (Or.inr (Or.inl ⟨hy, hx, qx⟩))
      · by_cases hx0 : 0 ≤ x
        · by_cases hy0 : 0 ≤ y
          · rcases dig_total (e := pe P E) compat_false hne with h | h
            · exact Or.inl (mkB _ _ hx hy qx qy hx0 hy0 h)
            · exact Or.inr (mkB _ _ hy hx qy qx hy0 hx0 h)
          · exact Or.inl (Or.inr (Or.inr (Or.inl ⟨hx, hy, qx, qy, hx0, by omega⟩)))
        · by_cases hy0 : 0 ≤ y
          · exact Or.inr (Or.inr (Or.inr (Or.inl ⟨hy, hx, qy, qx, hy0, by omega⟩)))
          · rcases dig_total (e := pe P E) hcN hne with h | h
            · exact Or.inl (mkN _ _ hx hy qx qy (by omega) (by omega) h)
            · exact Or.inr (mkN _ _ hy hx qy qx (by omega) (by omega) h)
  have nP : ∀ x, x < 0 → K < -x → ¬ P x := fun x h h' hp => by
    have := ((I.neg x h).1 hp).2; omega
  -- (I1)
  have I1' : ∀ a b, lt' a b → lt' b (2*b-a) → XS S (3*b-2*a) → lt' (3*b-2*a) (2*b-a) := by
    intro a b hab hbc hd
    have hne : a ≠ b := by intro h; subst h; exact irr' _ hab
    obtain ⟨k, s1, s2, s3⟩ := ap_split hne
    have qa := (dom' _ _ hab).1
    have qb := (dom' _ _ hab).2
    have qc := (dom' _ _ hbc).2
    by_cases hcP : P (2*b-a)
    · have x1 := toP _ _ hbc hcP
      have x2 := toP _ _ hab x1.1
      have h := I.I1 a b x2.2 x1.2 hd
      exact Or.inl ⟨(I.dom _ _ h).1, hcP, h⟩
    by_cases hc0 : 0 ≤ 2*b-a
    · -- c in B
      by_cases hbP : P b
      · have x1 := toP _ _ hab hbP
        by_cases hd0 : 0 ≤ 3*b-2*a
        · by_cases hdP : P (3*b-2*a)
          · exact Or.inr (Or.inl ⟨hdP, hcP, qc⟩)
          · have ho : old P k (cls k a) :=
              ⟨a, b, x1.1, hbP, rfl, s1.1.symm, by rw [s1.2]; cases bit k a <;> simp⟩
            have he := I.I2 a b k x1.2 s1 hc0 hd0 hcP hdP
            rw [← pe_old (P := P) (E := E) ho] at he
            have hpb : bit k b = pe P E k (cls k b) := by rw [← s1.1]; exact he.symm
            have hpc := split_pref_not (P := P) (E := E) s2 hpb
            have hpd := not_split_pref (P := P) (E := E) s3 hpc
            have hAd : A (3*b-2*a) := by
              refine Cl.sat k (2*b-a) _ (Q_A _ qc hc0) ?_ s3.1.symm hpc (by rw [hpd, s3.1]) hd0 ?_
              · rw [← s2.1, ← s1.1]; exact ho
              · have := Plo b hbP; omega
            exact mkB _ _ hdP hcP (Or.inr (Or.inl hAd)) qc hd0 hc0
              (ltB_of_pref (split_symm s3) hpd)
        · -- d < 0
          have hSd : S (-(3*b-2*a)) := by rcases hd with h | h; omega; exact h
          have := I.le a x1.1
          have hdP : P (3*b-2*a) := (I.neg _ (by omega)).2 ⟨hSd, by omega⟩
          exact Or.inr (Or.inl ⟨hdP, hcP, qc⟩)
      · have x2 := toB _ _ hbc hbP hc0
        have hpb := ltB_pref s2 x2.2.2
        by_cases haP : P a
        · by_cases hd0 : 0 ≤ 3*b-2*a
          · by_cases hdP : P (3*b-2*a)
            · exact Or.inr (Or.inl ⟨hdP, hcP, qc⟩)
            · by_cases ho : old P k (cls k a)
              · have hpc := split_pref_not (P := P) (E := E) s2 hpb
                have hpd := not_split_pref (P := P) (E := E) s3 hpc
                have hAd : A (3*b-2*a) := by
                  refine Cl.sat k (2*b-a) _ (Q_A _ qc hc0) ?_ s3.1.symm hpc (by rw [hpd, s3.1]) hd0 ?_
                  · rw [← s2.1, ← s1.1]; exact ho
                  · omega
                exact mkB _ _ hdP hcP (Or.inr (Or.inl hAd)) qc hd0 hc0
                  (ltB_of_pref (split_symm s3) hpd)
              · exfalso
                have h1 := pe_new (E := E) ho haP rfl
                exact split_pref_not (P := P) (E := E) s1 h1.symm hpb
          · have hSd : S (-(3*b-2*a)) := by rcases hd with h | h; omega; exact h
            have := I.le a haP
            have hdP : P (3*b-2*a) := (I.neg _ (by omega)).2 ⟨hSd, by omega⟩
            exact Or.inr (Or.inl ⟨hdP, hcP, qc⟩)
        · exfalso
          have x1 := toB _ _ hab haP x2.2.1
          exact split_pref_not s1 (ltB_pref s1 x1.2.2) hpb
    · -- c in N
      have hSc := (Q_neg _ (by omega)).1 qc
      have hcK : K < -(2*b-a) := by
        apply Classical.byContradiction; intro h
        exact hcP ((I.neg _ (by omega)).2 ⟨hSc.1, by omega⟩)
      by_cases hd0 : 0 ≤ 3*b-2*a
      · -- a < b < c < 0 ≤ d : three negatives
        exfalso
        have ha := (Q_neg a (by omega)).1 qa
        have hb := (Q_neg b (by omega)).1 qb
        have x1 := toN _ _ hab (nP a (by omega) (by omega)) (by omega)
        have x2 := toN _ _ hbc (nP b (by omega) (by omega)) (by omega)
        exact no_rev s1 s2 x1.2.2 x2.2.2 (by omega)
      have hSd : S (-(3*b-2*a)) := by rcases hd with h | h; omega; exact h
      by_cases hb0 : 0 ≤ b
      · -- exactly two negatives
        have haM := hAM a (Q_A a qa (by omega))
        have qd : Q (3*b-2*a) := (Q_neg _ (by omega)).2 ⟨hSd, by omega⟩
        by_cases hdP : P (3*b-2*a)
        · exact Or.inr (Or.inl ⟨hdP, hcP, qc⟩)
        have haP : ¬ P a := fun h => by have := I.le a h; omega
        have x1 := toB _ _ hab haP hb0
        have hpa := ltB_pref s1 x1.2.2
        have hpb := split_pref_not (P := P) (E := E) s1 hpa
        have hpc := not_split_pref (P := P) (E := E) s2 hpb
        have hpd := split_pref_not (P := P) (E := E) s3 hpc
        have hb1 : b ≠ 0 := fun h => x1.1 (h ▸ I.zero)
        refine mkN _ _ hdP hcP qd qc (by omega) (by omega) ((ord_dig hcN s3 hpc).1 ?_)
        by_cases hm : meets P (k+1) (cls (k+1) (3*b-2*a))
        · exact Or.inl hm
        · right
          obtain ⟨j, hj, j1, j2⟩ := last_level (m0 _) k hm
          refine ⟨j, a, Q_A a qa (by omega), j1, j2, ?_, ?_⟩
          · exact cls_mono hj (s1.1.trans (s2.1.trans s3.1))
          · have := g2 a _ hSd
            have := g1 a
            omega
      · have hb := (Q_neg b (by omega)).1 qb
        by_cases ha0 : 0 ≤ a
        · -- three negatives
          apply Classical.byContradiction
          intro hnot
          by_cases hbP : P b
          · have haP := (toP _ _ hab hbP).1
            have h1 := I.le a haP
            have h2 := ((I.neg b (by omega)).1 hbP).2
            refine hG.2 (-b) (-(2*b-a)) hb.1 hSc.1 ?_ h2 hcK (by omega)
            have : 2 * -(2*b-a) - -b = -(3*b-2*a) := by omega
            rw [this]; exact hSd
          · have hdK : -(3*b-2*a) ≤ K' := by have := gK' _ hSd; omega
            have qd : Q (3*b-2*a) := (Q_neg _ (by omega)).2 ⟨hSd, hdK⟩
            have hdP := nP (3*b-2*a) (by omega) (by omega)
            have x2 := toN _ _ hbc hbP (by omega)
            apply hnot
            refine mkN _ _ hdP hcP qd qc (by omega) (by omega) ?_
            apply Classical.byContradiction
            intro hnd
            obtain ⟨j, y0, hj, f1, f2, f3, f4⟩ := fwd s2 s3 x2.2.2 hnd
            have hcl : cls j a = cls j b := cls_mono hj s1.1
            have hAa := Q_A a qa ha0
            obtain ⟨y1, c1, c2, c3, c4⟩ : ∃ y1, A y1 ∧ cls j y1 = cls j b ∧ -b ≤ gap y1 ∧
                a ≤ gap y1 := by
              have := g1 a
              by_cases hle : gap y0 ≤ gap a
              · exact ⟨a, hAa, hcl, by omega, this⟩
              · exact ⟨y0, f1, f2, f3, by omega⟩
            have c5 := f4 y1 c1 c2
            have c6 := g2 y1 _ hSd
            refine (gg y1).2 (-b) (-(2*b-a)) hb.1 hSc.1 ?_ c3 (by omega) (by omega)
            have : 2 * -(2*b-a) - -b = -(3*b-2*a) := by omega
            rw [this]; exact hSd
        · -- four negatives
          have ha := (Q_neg a (by omega)).1 qa
          have k2 := I.gapK _ hSc.1
          have l4 := gK' _ hSd
          have hbK2 : K < -b := by omega
          have x2 := toN _ _ hbc (nP b (by omega) hbK2) (by omega)
          by_cases hdir : a < b
          · exfalso
            have x1 := toN _ _ hab (nP a (by omega) (by omega)) (by omega)
            exact no_rev s1 s2 x1.2.2 x2.2.2 (by omega)
          · have qd : Q (3*b-2*a) := (Q_neg _ (by omega)).2 ⟨hSd, by omega⟩
            refine mkN _ _ (nP _ (by omega) (by omega)) hcP qd qc (by omega) (by omega) ?_
            apply Classical.byContradiction
            intro hnd
            obtain ⟨j, y0, hj, f1, f2, f3, f4⟩ := fwd s2 s3 x2.2.2 hnd
            have c5 := f4 y0 f1 f2
            have c6 := g2 y0 _ hSd
            have c7 := g2 y0 _ hSc.1
            omega
  -- (I2)
  have I2' : ∀ a b k, lt' a b → split k a b → 0 ≤ 2*b-a → 0 ≤ 3*b-2*a → ¬ Q (2*b-a) →
      ¬ Q (3*b-2*a) → E' k (cls k a) = bit k b := by
    intro a b k hab s1 hc0 hd0 hcQ hdQ
    obtain ⟨s2, s3⟩ := split_ap s1
    have qa := (dom' _ _ hab).1
    have qb := (dom' _ _ hab).2
    show (if old P k (cls k a) then E k (cls k a) else !(pe P E k (cls k a))) = bit k b
    by_cases hbP : P b
    · have x1 := toP _ _ hab hbP
      have ho : old P k (cls k a) :=
        ⟨a, b, x1.1, hbP, rfl, s1.1.symm, by rw [s1.2]; cases bit k a <;> simp⟩
      rw [if_pos ho]
      exact I.I2 a b k x1.2 s1 hc0 hd0 (fun h => hcQ (PQ _ h)) (fun h => hdQ (PQ _ h))
    by_cases hb0 : 0 ≤ b
    · -- b in B
      by_cases ho : old P k (cls k a)
      · rw [if_pos ho, ← pe_old (P := P) (E := E) ho]
        apply Classical.byContradiction
        intro hne
        have hpb : bit k b ≠ pe P E k (cls k b) := by rw [← s1.1]; exact fun h => hne h.symm
        have hpc := not_split_pref (P := P) (E := E) s2 hpb
        apply hcQ
        right; left
        refine Cl.sat k b _ (Q_A b qb hb0) (by rw [← s1.1]; exact ho) s2.1.symm hpb
          (by rw [hpc, s2.1]) hc0 ?_
        have : -K ≤ a := by
          by_cases haP : P a
          · exact Plo a haP
          · have := (toB _ _ hab haP hb0).2.1; omega
        omega
      · rw [if_neg ho, s1.2]
        have : pe P E k (cls k a) = bit k a := by
          by_cases haP : P a
          · exact pe_new ho haP rfl
          · exact (ltB_pref s1 (toB _ _ hab haP hb0).2.2).symm
        rw [this]
    · -- b in N
      have hb := (Q_neg b (by omega)).1 qb
      have hbK : K < -b := by
        apply Classical.byContradiction; intro h
        exact hbP ((I.neg _ (by omega)).2 ⟨hb.1, by omega⟩)
      have haP : ¬ P a := fun h => by have := Plo a h; omega
      have x1 := toN _ _ hab haP (by omega)
      by_cases ho : old P k (cls k a)
      · rw [if_pos ho, ← pe_old (P := P) (E := E) ho]
        apply Classical.byContradiction
        intro hne
        have hpb : bit k b ≠ pe P E k (cls k b) := by rw [← s1.1]; exact fun h => hne h.symm
        rcases dig_lt hcN s1 x1.2.2 with h | h
        · exact h.1 (not_split_pref (split_symm s1) hpb)
        · exact h.2 (Or.inl (old_meets (by rw [← s1.1]; exact ho)))
      · rw [if_neg ho]
        apply Classical.byContradiction
        intro hne
        have hpb : bit k b = pe P E k (cls k b) := by
          rw [← s1.1]; revert hne; cases bit k b <;> cases pe P E k (cls k a) <;> simp
        have hpa := split_pref_not (P := P) (E := E) (split_symm s1) hpb
        have hfree := new_free ho hpa
        rcases dig_lt hcN s1 x1.2.2 with h | h
        · rcases h.2 with h | h
          · exact hfree h
          · obtain ⟨j, y, hy, j1, j2, j3, j4⟩ := h
            have hjk : j ≤ k := by
              apply Classical.byContradiction; intro hc
              exact hfree (meets_mono (by omega) j1)
            have hca : cls (k+1) (2*b-a) = cls (k+1) a := by
              refine (cls_succ k _ _).2 ⟨(s1.1.trans s2.1).symm, ?_⟩
              rw [s2.2, s1.2]; simp
            apply hcQ
            right; left
            refine Cl.fill j y _ hy (by rw [j3]; exact j1) ?_ ?_ hc0 (by omega)
            · rw [j3]; exact cls_mono (by omega) hca
            · rw [cls_mono (show j+1 ≤ k+1 by omega) hca]; exact j2
        · exact hpa h.1
  refine ⟨Q, lt', E', M', K', ⟨⟨dom', irr', trans', total', PQ _ I.zero, Q_neg, gK', ?_, by omega,
    hKK, I1', I2'⟩, hGK'⟩, hM'1, fun x h0 h1 => Or.inr (Or.inl (Cl.seed x h0 h1)), PQ, ?_, ?_⟩
  · intro x hx
    rcases hx with h | h | h
    · have := I.le x h; omega
    · exact hAM x h
    · omega
  · intro x y h; have := I.dom _ _ h; exact Or.inl ⟨this.1, this.2, h⟩
  · intro x y h hy; exact (toP x y h hy).2

structure StS (S : Int → Prop) where
  P : Int → Prop
  lt : Int → Int → Prop
  E : Nat → Int → Bool
  M : Int
  K : Int
  inv : Inv S P lt E M K
  good : Good S K

/-- the one-element start P = (0) -/
def startS (S : Int → Prop) : StS S where
  P := fun x => x = 0
  lt := fun _ _ => False
  E := fun _ _ => false
  M := 0
  K := 0
  inv := by
    constructor
    · intro _ _ h; exact h.elim
    · intro _ h; exact h
    · intro _ _ _ h; exact h.elim
    · intro x y hx hy h; exact absurd (hx.trans hy.symm) h
    · rfl
    · intro x hx
      constructor
      · intro h; omega
      · intro h; omega
    · intro s _ h; omega
    · intro x hx; omega
    · omega
    · omega
    · intro _ _ h; exact h.elim
    · intro _ _ _ h; exact h.elim
  good := ⟨fun s _ h => by omega, fun s1 s2 _ _ _ h1 h2 h3 => by omega⟩

/-- one state extends another -/
def ExtS {S} (s t : StS S) : Prop :=
  s.M + 1 ≤ t.M ∧ (∀ x, 0 ≤ x → x ≤ s.M+1 → t.P x) ∧ (∀ x, s.P x → t.P x) ∧
    (∀ x y, s.lt x y → t.lt x y) ∧ (∀ x y, t.lt x y → s.P y → s.lt x y)

/-- The order version. -/
theorem gap_orderS (S : Int → Prop) (G : ∀ N : Int, ∃ K, N ≤ K ∧ Good S K) :
    ∃ r : Int → Int → Prop, (∀ x y, r x y → XS S x ∧ XS S y) ∧
      (∀ x y z, r x y → r y z → r x z) ∧ (∀ x, ¬ r x x) ∧
      (∀ x y, XS S x → XS S y → x ≠ y → r x y ∨ r y x) ∧
      (∀ x, XS S x → ∃ L : Int, ∀ y, r y x → -L ≤ y ∧ y ≤ L) ∧
      (∀ a b, r a b → r b (2*b-a) → XS S (3*b-2*a) → r (3*b-2*a) (2*b-a)) := by
  obtain ⟨gap, g1, g2, g3⟩ := exists_pt (Good S) G
  have ex : ∀ s : StS S, ∃ t : StS S, ExtS s t := by
    intro s
    obtain ⟨P', lt', E', M', K', h1, h2⟩ := stepS g1 g2 g3 s.inv s.good
    exact ⟨⟨P', lt', E', M', K', h1.1, h1.2⟩, h2⟩
  let q : Nat → StS S := fun n => Nat.rec (startS S) (fun _ s => Classical.choose (ex s)) n
  have hq : ∀ n, ExtS (q n) (q (n+1)) := fun n => Classical.choose_spec (ex (q n))
  have hM : ∀ n : Nat, (n:Int) ≤ (q n).M := by
    intro n
    induction n with
    | zero => exact (q 0).inv.M0
    | succ n ih => have := (hq n).1; omega
  have Pm : ∀ m n, m ≤ n → ∀ x, (q m).P x → (q n).P x := by
    intro m n h
    induction h with
    | refl => exact fun _ h => h
    | step _ ih => exact fun x h => (hq _).2.2.1 x (ih x h)
  have lm : ∀ m n, m ≤ n → ∀ x y, (q m).lt x y → (q n).lt x y := by
    intro m n h
    induction h with
    | refl => exact fun _ _ h => h
    | step _ ih => exact fun x y h => (hq _).2.2.2.1 x y (ih x y h)
  have lb : ∀ m n, m ≤ n → ∀ x y, (q n).lt x y → (q m).P y → (q m).lt x y := by
    intro m n h
    induction h with
    | refl => exact fun _ _ h _ => h
    | step hs ih => exact fun x y h hy => ih x y ((hq _).2.2.2.2 x y h (Pm _ _ hs y hy)) hy
  have PX : ∀ n x, (q n).P x → XS S x := by
    intro n x hx
    by_cases h : x < 0
    · exact Or.inr (((q n).inv.neg x h).1 hx).1
    · exact Or.inl (by omega)
  have cov : ∀ x, XS S x → ∃ n, (q n).P x := by
    intro x hx
    by_cases h : x < 0
    · refine ⟨x.natAbs, ((q _).inv.neg x h).2 ⟨?_, ?_⟩⟩
      · rcases hx with h' | h'
        · omega
        · exact h'
      · have := hM x.natAbs
        have := (q x.natAbs).inv.MK
        omega
    · refine ⟨x.natAbs + 1, (hq x.natAbs).2.1 x (by omega) ?_⟩
      have := hM x.natAbs; omega
  refine ⟨fun x y => ∃ n, (q n).lt x y, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · intro x y ⟨n, h⟩
    have := (q n).inv.dom _ _ h
    exact ⟨PX n x this.1, PX n y this.2⟩
  · intro x y z ⟨m, h1⟩ ⟨n, h2⟩
    exact ⟨m+n, (q (m+n)).inv.trans _ _ _ (lm m _ (by omega) _ _ h1) (lm n _ (by omega) _ _ h2)⟩
  · intro x ⟨n, h⟩; exact (q n).inv.irr x h
  · intro x y hx hy hne
    obtain ⟨m, hm⟩ := cov x hx
    obtain ⟨n, hn⟩ := cov y hy
    rcases (q (m+n)).inv.total x y (Pm m _ (by omega) _ hm) (Pm n _ (by omega) _ hn) hne with h | h
    · exact Or.inl ⟨_, h⟩
    · exact Or.inr ⟨_, h⟩
  · intro x hx
    obtain ⟨m, hm⟩ := cov x hx
    refine ⟨(q m).K, ?_⟩
    intro y ⟨n, h⟩
    have h1 := lb m (m+n) (by omega) y x (lm n _ (by omega) _ _ h) hm
    have h2 := ((q m).inv.dom _ _ h1).1
    have h3 := (q m).inv.le y h2
    have h4 := (q m).inv.MK
    have h5 := (q m).inv.M0
    refine ⟨?_, by omega⟩
    by_cases h0 : y < 0
    · have := (((q m).inv.neg y h0).1 h2).2; omega
    · omega
  · intro a b ⟨m, h1⟩ ⟨n, h2⟩ hd
    exact ⟨m+n, (q (m+n)).inv.I1 a b (lm m _ (by omega) _ _ h1) (lm n _ (by omega) _ _ h2) hd⟩

/-- **Theorem G\*.**  If S has arbitrarily large good K, then N₀ ∪ (−S) has a listing without a
    monotone 4-term arithmetic progression. -/
theorem gap_star (S : Int → Prop) (G : ∀ N : Int, ∃ K, N ≤ K ∧ Good S K) :
    ∃ f : Nat → Int, IsListing f (fun x => 0 ≤ x ∨ S (-x)) ∧ ¬ HasMono4AP f := by
  obtain ⟨r, dom, trans, irr, total, bdd, clos⟩ := gap_orderS S G
  obtain ⟨f, h1, h2, h3⟩ := listing (X := XS S) trans irr total bdd
    (fun L => ⟨L.natAbs + 1, Or.inl (by omega), by omega⟩)
  refine ⟨f, ⟨?_, ?_⟩, ?_⟩
  · intro i j h
    rcases Nat.lt_trichotomy i j with hl | hl | hl
    · have := h2 i j hl; rw [h] at this; exact absurd this (irr _)
    · exact hl
    · have := h2 j i hl; rw [h] at this; exact absurd this (irr _)
  · intro x
    exact ⟨h3 x, fun ⟨i, e⟩ => e ▸ h1 i⟩
  · intro ⟨i1, i2, i3, i4, a, d, l1, l2, l3, _, e1, e2, e3, e4⟩
    have r1 := h2 _ _ l1
    have r2 := h2 _ _ l2
    have r3 := h2 _ _ l3
    have x4 := h1 i4
    rw [e1, e2] at r1
    rw [e2, e3] at r2
    rw [e3, e4] at r3
    rw [e4] at x4
    have a1 : a + 2*d = 2*(a+d) - a := by omega
    have a2 : a + 3*d = 3*(a+d) - 2*a := by omega
    rw [a1] at r2 r3
    rw [a2] at r3 x4
    exact irr _ (trans _ _ _ r3 (clos _ _ r1 r2 x4))

/-! ## Corollaries -/

/-- (A) + (G) make every nonnegative gap point good, so G* contains the gap theorem. -/
theorem good_of_A {S : Int → Prop} {K : Int} (hK : GapAt S K) (hA : CondA S) : Good S K := by
  refine ⟨hK, ?_⟩
  intro s1 s2 h1 h2 h3 a b _
  have := hK s2 h2
  exact hA s1 s2 _ h1 h2 h3 (by omega) (by omega) (by omega)

theorem gap_theorem' (S : Int → Prop) (G : ∀ N : Int, ∃ K, N ≤ K ∧ GapAt S K) (A : CondA S) :
    ∃ f : Nat → Int, IsListing f (fun x => 0 ≤ x ∨ S (-x)) ∧ ¬ HasMono4AP f :=
  gap_star S fun N => let ⟨K, h1, h2⟩ := G N; ⟨K, h1, good_of_A h2 A⟩

/-- (G3): S ∩ (K,3K] = ∅ for arbitrarily large K suffices. -/
theorem gap_three (S : Int → Prop) (G : ∀ N : Int, ∃ K, N ≤ K ∧ ∀ s, S s → ¬ (K < s ∧ s ≤ 3*K)) :
    ∃ f : Nat → Int, IsListing f (fun x => 0 ≤ x ∨ S (-x)) ∧ ¬ HasMono4AP f := by
  apply gap_star S
  intro N
  obtain ⟨K, h1, h2⟩ := G N.natAbs
  refine ⟨K, by omega, fun s hs hc => h2 s hs (by omega), ?_⟩
  intro s1 s2 _ hs2 _ a b c
  exact h2 s2 hs2 (by omega)

/-- Any unbounded sequence of voids: delete only the −s with κ i < s ≤ 3 κ i for some i. -/
theorem voids (κ : Nat → Int) (h : ∀ N : Int, ∃ i, N ≤ κ i) :
    ∃ f : Nat → Int, IsListing f (fun x => 0 ≤ x ∨ ∀ i, ¬ (κ i < -x ∧ -x ≤ 3 * κ i)) ∧
      ¬ HasMono4AP f :=
  gap_three (fun s => ∀ i, ¬ (κ i < s ∧ s ≤ 3 * κ i))
    fun N => let ⟨i, hi⟩ := h N; ⟨κ i, hi, fun _ hs => hs i⟩

end Gap

#print axioms Gap.gap_star
#print axioms Gap.gap_theorem'
#print axioms Gap.gap_three
#print axioms Gap.voids
