/-
  Erdős #195, session 28, agent lean-1.  Theorem M with Bad(S) = ∅, main proof.
  Core Lean 4.14.0; imports ThmM1.lean (and through it GapStar, GapTheorem).
-/
import ThmM1
open Classical

namespace Gap

structure InvM (S : Int → Prop) (P : Int → Prop) (lt : Int → Int → Prop)
    (E : Nat → Int → Bool) (M K : Int) : Prop where
  dom : ∀ x y, lt x y → P x ∧ P y
  irr : ∀ x, ¬ lt x x
  trans : ∀ x y z, lt x y → lt y z → lt x z
  total : ∀ x y, P x → P y → x ≠ y → lt x y ∨ lt y x
  zero : P 0
  neg : ∀ x, x < 0 → (P x ↔ S (-x) ∧ -x ≤ K)
  nojump : NoJump S M K
  le : ∀ x, P x → x ≤ M
  M0 : 0 ≤ M
  MK : 2*M ≤ K
  I1 : ∀ a b, lt a b → lt b (2*b-a) → XS S (3*b-2*a) → lt (3*b-2*a) (2*b-a)
  I2 : ∀ a b k, lt a b → split k a b → 0 ≤ 2*b-a → 0 ≤ 3*b-2*a → ¬ P (2*b-a) → ¬ P (3*b-2*a) →
    E k (cls k a) = bit k b

/-- greatest element of p, or −1 -/
noncomputable def mx (p : Int → Prop) : Int :=
  if h : ∃ m, p m ∧ ∀ x, p x → x ≤ m then Classical.choose h else -1

theorem mx_spec {p : Int → Prop} (B : Int) (hB : ∀ x, p x → x ≤ B) :
    (∀ x, p x → x ≤ mx p) ∧ (mx p = -1 ∨ p (mx p)) := by
  by_cases h : ∃ m, p m ∧ ∀ x, p x → x ≤ m
  · have e : mx p = Classical.choose h := dif_pos h
    have := Classical.choose_spec h
    rw [e]; exact ⟨this.2, Or.inr this.1⟩
  · have e : mx p = -1 := dif_neg h
    refine ⟨?_, Or.inl e⟩
    intro x hx
    exfalso; apply h
    -- maximum of a bounded nonempty set
    have : ∀ (n : Nat) (x0 : Int), p x0 → B - x0 ≤ n → ∃ m, p m ∧ ∀ x, p x → x ≤ m := by
      intro n
      induction n with
      | zero => intro x0 h0 hd; exact ⟨x0, h0, fun x hx => by have := hB x hx; omega⟩
      | succ n ih =>
        intro x0 h0 hd
        by_cases h : ∃ x, p x ∧ x0 < x
        · obtain ⟨x, hx, hl⟩ := h; exact ih x hx (by omega)
        · refine ⟨x0, h0, fun x hx => ?_⟩
          apply Classical.byContradiction; intro hc
          exact h ⟨x, hx, by omega⟩
    exact this (B - x).toNat x hx (by omega)

/-- first-in-order rule of the negative block: the non-preferred child comes first at declared
    nodes and below the threshold X -/
def lwM (P : Int → Prop) (L : Nat) (X : Int → Int) (k : Nat) (x : Int) : Prop :=
  decl P L k (cls k x) ∨ -x ≤ X x

theorem decl_mono {P L j k} {x : Int} (h : j ≤ k) (hd : decl P L k (cls k x)) :
    decl P L j (cls j x) := by
  rcases hd with hd | hd
  · exact Or.inl (meets_mono h hd)
  · exact Or.inr (by omega)

theorem free_same {P L k x y} (h : ¬ decl P L k (cls k x)) (hc : cls k y = cls k x) :
    SameC P L x y :=
  ⟨k, Nat.le_of_not_lt fun h' => h (Or.inr h'), fun h' => h (Or.inl h'), hc⟩

theorem compat_M {P L X} : Compat (lwM P L X) := by
  intro j k x y hjk hc h1 h2
  have hy : ¬ decl P L j (cls j y) := fun h => h2 (Or.inl h)
  have hly : ¬ -y ≤ X y := fun h => h2 (Or.inr h)
  have hcj : cls j x = cls j y := cls_mono (Nat.le_succ j) hc
  have hx : -x ≤ X x := by
    rcases h1 with h | h
    · rw [hcj] at h; exact absurd h hy
    · exact h
  refine ⟨Or.inr hx, ?_⟩
  intro h
  rcases h with h | h
  · exact hy (decl_mono (by omega) h)
  · exact hly h

theorem dig_lt' {e lw k x y} (hc : Compat lw) (hs : split k x y) (h : lex (dig e lw) x y) :
    (bit k x ≠ e k (cls k x) ∧ lw k x) ∨ (bit k x = e k (cls k x) ∧ ¬ lw k y) := dig_lt hc hs h

theorem np {e : Nat → Int → Bool} {k x y} (hs : split k x y) (h : bit k x ≠ e k (cls k x)) :
    bit k y = e k (cls k y) := by
  rw [← hs.1, hs.2]; revert h; cases bit k x <;> cases e k (cls k x) <;> simp
theorem pn {e : Nat → Int → Bool} {k x y} (hs : split k x y) (h : bit k x = e k (cls k x)) :
    bit k y ≠ e k (cls k y) := by
  rw [← hs.1, hs.2]; revert h; cases bit k x <;> cases e k (cls k x) <;> simp

/-- tree order, preferred child first -/
noncomputable def ltP (e : Nat → Int → Bool) : Int → Int → Prop := lex (dig e (fun _ _ => False))
theorem ltP_pref {e k x y} (hs : split k x y) (h : ltP e x y) : bit k x = e k (cls k x) := by
  rcases dig_lt compat_false hs h with h | h
  · exact h.2.elim
  · exact h.1
theorem ltP_of {e k x y} (hs : split k x y) (h : bit k x = e k (cls k x)) : ltP e x y :=
  (ord_dig compat_false hs h).2 (fun h => h)

theorem stepM {S : Int → Prop} {L : Nat} {gp : Int → Int → Int}
    (hC : ∀ m N : Int, ∃ T, N ≤ T ∧ NoJump S m T)
    (g1 : ∀ r y, y ≤ gp r y) (gg : ∀ r y, GoodC S L r (gp r y))
    (g3 : ∀ r x y, x ≤ gp r y → gp r x ≤ gp r y)
    {P lt E M K} (I : InvM S P lt E M K) :
    ∃ P' lt' E' M' K', InvM S P' lt' E' M' K' ∧ M + 1 ≤ M' ∧ (∀ x, 0 ≤ x → x ≤ M+1 → P' x) ∧
      (∀ x, P x → P' x) ∧ (∀ x y, lt x y → lt' x y) ∧ (∀ x y, lt' x y → P y → lt x y) := by
  have hM := I.M0
  have hK := I.MK
  have Plo : ∀ x, P x → -K ≤ x := by
    intro x hx
    by_cases h : x < 0
    · have := ((I.neg x h).1 hx).2; omega
    · omega
  have PB : ∀ p, P p → -(M+K) ≤ p ∧ p ≤ M+K := fun p hp => by
    have := Plo p hp; have := I.le p hp; omega
  obtain ⟨D0, hD0⟩ := old_bounded (P := P) (M := M) (K := K) (fun x hx => ⟨Plo x hx, I.le x hx⟩)
  -- the closure (φ is irrelevant for it)
  let e0 := prf P E (fun _ _ => false) L
  let A : Int → Prop := fun x => ∃ y, 0 ≤ y ∧ y ≤ M+1 ∧ RR P e0 gp L K y x
  obtain ⟨LA, hLA⟩ : ∃ LA : Int, ∀ x, A x → x ≤ LA := by
    obtain ⟨B, hB⟩ := collect (R := fun y x => RR P e0 gp L K y x) (fun _ => True) (M+2).toNat
      (fun z hz _ => RR_bounded (D := D0 + L) (by omega) PB
        (fun k r h => by have := hD0 k r h; omega) (by omega) g1 g3 z hz)
    exact ⟨B, fun x ⟨y, a, b, c⟩ => hB y a (by omega) trivial x c⟩
  have A_nonneg : ∀ x, A x → 0 ≤ x := by
    intro x ⟨y, a, _, c⟩
    cases c <;> assumption
  have A_seed : ∀ x, 0 ≤ x → x ≤ M+1 → A x := fun x a b => ⟨x, a, b, RR.refl⟩
  have A_fill : ∀ y x, A y → SameC P L y x → 0 ≤ x → x ≤ gp (cls L y) y → A x := by
    intro y x ⟨s, a, b, c⟩ ⟨j, j1, j2, j3⟩ h0 h1
    exact ⟨s, a, b, RR.step _ _ c h0 (Or.inr ⟨j, j1, j2, j3, h1⟩)⟩
  -- thresholds
  let X : Int → Int := fun x => mx (fun v => ∃ y, A y ∧ SameC P L x y ∧ v = gp (cls L y) y)
  have clsL : ∀ x y, SameC P L x y → cls L y = cls L x := fun x y ⟨c, a, _, h⟩ => cls_mono a h
  have Xs := fun x => mx_spec (p := fun v => ∃ y, A y ∧ SameC P L x y ∧ v = gp (cls L y) y)
    (gp (cls L x) LA) (by
      intro v ⟨y, h1, h2, h3⟩
      rw [h3, clsL x y h2]
      exact g3 _ _ _ (Int.le_trans (hLA y h1) (g1 _ _)))
  have X1 : ∀ x y, SameC P L x y → A y → y ≤ X x := fun x y h1 h2 =>
    Int.le_trans (g1 _ _) ((Xs x).1 _ ⟨y, h2, h1, rfl⟩)
  have X2 : ∀ x z, SameC P L x z → 0 ≤ z → z ≤ X x → A z := by
    intro x z h1 h0 h2
    rcases (Xs x).2 with h | ⟨y, a1, a2, a3⟩
    · have h : X x = -1 := h
      omega
    · refine A_fill y z a1 (sameC_trans (sameC_symm a2) h1) h0 ?_
      rw [← a3]; exact h2
  have X3 : ∀ x, GoodC S L (cls L x) (X x) := by
    intro x
    rcases (Xs x).2 with h | ⟨y, a1, a2, a3⟩
    · have h : X x = -1 := h
      rw [h]
      intro k a b a' b' _ hc
      have h1 := hc.2.2.2.2.2.1
      have h2 := hc.2.2.2.2.2.2.2.1
      omega
    · have : X x = gp (cls L y) y := a3
      rw [this, clsL x y a2]; exact gg _ _
  have X4 : ∀ x y, SameC P L x y → X x = X y := by
    intro x y h
    show mx _ = mx _
    congr 1
    funext v
    apply propext
    constructor
    · intro ⟨z, a, b, c⟩; exact ⟨z, a, sameC_trans (sameC_symm h) b, c⟩
    · intro ⟨z, a, b, c⟩; exact ⟨z, a, sameC_trans h b, c⟩
  -- orientation of free nodes
  let φ : Nat → Int → Bool := fun k r =>
    decide (∃ a b, Cross S (X a) a b ∧ split k a b ∧ cls k a = r ∧ bit k a = false)
  let e := prf P E φ L
  have hφ : ∀ k a b, ¬ decl P L k (cls k a) → split k a b → Cross S (X a) a b →
      bit k a ≠ e k (cls k a) := by
    intro k a b hf hs hc
    have he : e k (cls k a) = φ k (cls k a) := prf_free hf
    rw [he]
    cases hb : bit k a with
    | false =>
      have : φ k (cls k a) = true := by
        show decide _ = true
        rw [decide_eq_true_eq]
        exact ⟨a, b, hc, hs, rfl, hb⟩
      rw [this]; simp
    | true =>
      intro h
      have h' : decide (∃ a' b', Cross S (X a') a' b' ∧ split k a' b' ∧ cls k a' = cls k a ∧
        bit k a' = false) = true := h.symm
      rw [decide_eq_true_eq] at h'
      obtain ⟨a', b', c1, c2, c3, c4⟩ := h'
      have hL : L ≤ k := Nat.le_of_not_lt fun h' => hf (Or.inr h')
      rw [← X4 a a' (free_same hf c3)] at c1
      have := X3 a k a b a' b' hL hc c1 hs c2 c3.symm rfl
      rw [hb, c4] at this; simp at this
  have A_sat : ∀ k y x, A y → decl P L k (cls k y) → cls k x = cls k y → bit k y ≠ e k (cls k y) →
      bit k x = e k (cls k y) → 0 ≤ x → x ≤ 2*y+K → A x := by
    intro k y x ⟨s, a, b, c⟩ h1 h2 h3 h4 h5 h6
    have he : e k (cls k y) = e0 k (cls k y) := prf_decl h1
    rw [he] at h3 h4
    exact ⟨s, a, b, RR.step _ _ c h5 (Or.inl ⟨k, h1, h2, h3, h4, h6⟩)⟩
  obtain ⟨M', hM'K, hM'1, hAM⟩ : ∃ M' : Int, K ≤ M' ∧ M + 1 ≤ M' ∧ ∀ x, A x → x ≤ M' := by
    refine ⟨M + 1 + K + LA.natAbs, by omega, by omega, ?_⟩
    intro x hx; have := hLA x hx; omega
  obtain ⟨K', hKK, hNJ⟩ := hC M' (2*M')
  have hcN : Compat (lwM P L X) := compat_M
  let lB := ltP e
  let lN : Int → Int → Prop := lex (dig e (lwM P L X))
  let Q : Int → Prop := fun x => P x ∨ A x ∨ (x < 0 ∧ S (-x) ∧ -x ≤ K')
  let lt' := ext P Q lt lB lN
  let E' : Nat → Int → Bool := fun k r => if decl P L k r then e k r else !(e k r)
  have P_A : ∀ x, P x → 0 ≤ x → A x := fun x hx h0 => A_seed x h0 (by have := I.le x hx; omega)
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
      · have := A_nonneg x h; omega
      · exact h.2
    · intro h; exact Or.inr (Or.inr ⟨hx, h⟩)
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
          · rcases dig_total (e := e) compat_false hne with h | h
            · exact Or.inl (mkB _ _ hx hy qx qy hx0 hy0 h)
            · exact Or.inr (mkB _ _ hy hx qy qx hy0 hx0 h)
          · exact Or.inl (Or.inr (Or.inr (Or.inl ⟨hx, hy, qx, qy, hx0, by omega⟩)))
        · by_cases hy0 : 0 ≤ y
          · exact Or.inr (Or.inr (Or.inr (Or.inl ⟨hy, hx, qy, qx, hy0, by omega⟩)))
          · rcases dig_total (e := e) hcN hne with h | h
            · exact Or.inl (mkN _ _ hx hy qx qy (by omega) (by omega) h)
            · exact Or.inr (mkN _ _ hy hx qy qx (by omega) (by omega) h)
  have nP : ∀ x, x < 0 → K < -x → ¬ P x := fun x h h' hp => by
    have := ((I.neg x h).1 hp).2; omega
  have XQ : ∀ x, Q x → XS S x := by
    intro x hx
    by_cases h : x < 0
    · exact Or.inr ((Q_neg x h).1 hx).1
    · exact Or.inl (by omega)
  -- no monotone triple of N ends with its smallest modulus
  have no_rev' : ∀ a b c k, split k a b → split k b c → lN a b → lN b c → -c < -a → False := by
    intro a b c k s1 s2 h1 h2 hz
    rcases dig_lt hcN s1 h1 with y1 | y1
    · rcases dig_lt hcN s2 h2 with y2 | y2
      · exact y2.1 (np s1 y1.1)
      · have hf : ¬ decl P L k (cls k c) := fun h => y2.2 (Or.inl h)
        have hcl : ¬ -c ≤ X c := fun h => y2.2 (Or.inr h)
        have hac : cls k a = cls k c := s1.1.trans s2.1
        have hX := X4 c a (free_same hf hac)
        rcases y1.2 with h | h
        · rw [hac] at h; exact hf h
        · omega
    · rcases dig_lt hcN s2 h2 with y2 | y2
      · exact y1.2 y2.2
      · exact pn s1 y1.1 y2.1
  -- failure of d < c after b < c in N
  have fwd' : ∀ b c d k, split k b c → split k c d → lN b c → ¬ lN d c →
      ¬ decl P L k (cls k b) ∧ bit k b ≠ e k (cls k b) ∧ -b ≤ X b ∧ X b < -d := by
    intro b c d k s2 s3 h1 h2
    rcases dig_lt hcN s2 h1 with y | y
    · have hpc := np s2 y.1
      have hnl : ¬ lwM P L X k d := fun h => h2 ((ord_dig hcN s3 hpc).1 h)
      have hbd : cls k b = cls k d := s2.1.trans s3.1
      have hf : ¬ decl P L k (cls k b) := fun h => hnl (Or.inl (hbd ▸ h))
      have hX := X4 b d (free_same hf hbd.symm)
      have h3 : ¬ -d ≤ X d := fun h => hnl (Or.inr h)
      refine ⟨hf, y.1, ?_, by omega⟩
      rcases y.2 with h | h
      · exact absurd h hf
      · exact h
    · exact absurd ((ord_dig hcN (split_symm s3) (np s3 (pn s2 y.1))).2 y.2) h2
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
    · -- c in B : a ∈ P and b preferred, or d already in P
      have hdP_of : P (3*b-2*a) → lt' (3*b-2*a) (2*b-a) := fun h => Or.inr (Or.inl ⟨h, hcP, qc⟩)
      have haP : P a := by
        by_cases hbP : P b
        · exact (toP _ _ hab hbP).1
        · apply Classical.byContradiction; intro haP
          have x2 := toB _ _ hbc hbP hc0
          have x1 := toB _ _ hab haP x2.2.1
          exact pn s1 (ltP_pref s1 x1.2.2) (ltP_pref s2 x2.2.2)
      have hbK : -K ≤ b := by
        by_cases hbP : P b
        · exact Plo b hbP
        · have := (toB _ _ hbc hbP hc0).2.1; omega
      by_cases hd0 : 0 ≤ 3*b-2*a
      · by_cases hdP : P (3*b-2*a)
        · exact hdP_of hdP
        have hpb : bit k b = e k (cls k b) := by
          by_cases hbP : P b
          · have x1 := toP _ _ hab hbP
            have ho : old P k (cls k a) :=
              ⟨a, b, x1.1, hbP, rfl, s1.1.symm, by rw [s1.2]; cases bit k a <;> simp⟩
            have he := I.I2 a b k x1.2 s1 hc0 hd0 hcP hdP
            have h2 : e k (cls k a) = E k (cls k a) := prf_old ho
            rw [← s1.1, h2]; exact he.symm
          · exact ltP_pref s2 (toB _ _ hbc hbP hc0).2.2
        have hpc := pn s2 hpb
        have hpd := np s3 hpc
        have hAd : A (3*b-2*a) := by
          refine A_sat k (2*b-a) _ (Q_A _ qc hc0) ?_ s3.1.symm hpc (by rw [hpd, s3.1]) hd0 (by omega)
          rw [← s2.1, ← s1.1]; exact Or.inl ⟨a, haP, rfl⟩
        exact mkB _ _ hdP hcP (Or.inr (Or.inl hAd)) qc hd0 hc0 (ltP_of (split_symm s3) hpd)
      · have hSd : S (-(3*b-2*a)) := by rcases hd with h | h; omega; exact h
        have := I.le a haP
        exact hdP_of ((I.neg _ (by omega)).2 ⟨hSd, by omega⟩)
    · -- c in N
      have hSc := (Q_neg _ (by omega)).1 qc
      have hcK : K < -(2*b-a) := by
        apply Classical.byContradiction; intro h
        exact hcP ((I.neg _ (by omega)).2 ⟨hSc.1, by omega⟩)
      by_cases hdir : a < b
      · -- increasing: impossible
        exfalso
        have x1 := toN _ _ hab (nP a (by omega) (by omega)) (by omega)
        have x2 := toN _ _ hbc (nP b (by omega) (by omega)) (by omega)
        exact no_rev' _ _ _ _ s1 s2 x1.2.2 x2.2.2 (by omega)
      have hSd : S (-(3*b-2*a)) := by rcases hd with h | h; omega; exact h
      by_cases hdP : P (3*b-2*a)
      · exact Or.inr (Or.inl ⟨hdP, hcP, qc⟩)
      by_cases hb0 : 0 ≤ b
      · -- two negatives
        have haA := Q_A a qa (by omega)
        have haM := hAM a haA
        have qd : Q (3*b-2*a) := (Q_neg _ (by omega)).2 ⟨hSd, by omega⟩
        have haP : ¬ P a := fun h => by have := I.le a h; omega
        have x1 := toB _ _ hab haP hb0
        have hpa := ltP_pref s1 x1.2.2
        have hpc := np s2 (pn s1 hpa)
        have hb1 : b ≠ 0 := fun h => x1.1 (h ▸ I.zero)
        have had : cls k (3*b-2*a) = cls k a := (s1.1.trans (s2.1.trans s3.1)).symm
        refine mkN _ _ hdP hcP qd qc (by omega) (by omega) ((ord_dig hcN s3 hpc).1 ?_)
        by_cases hdc : decl P L k (cls k (3*b-2*a))
        · exact Or.inl hdc
        · right
          rw [had] at hdc
          have hX := X4 _ _ (free_same hdc had)
          have haX := X1 a a (free_same hdc rfl) haA
          apply Classical.byContradiction
          intro hc
          exact hφ k a b hdc s1 ⟨by omega, XQ a qa, XQ b qb, XQ _ qc, hd, by omega, hb1, haX,
            by omega, by omega⟩ hpa
      · -- three or four negatives
        have hSb := (Q_neg b (by omega)).1 qb
        have haM : a ≤ M' := by
          by_cases h : 0 ≤ a
          · exact hAM a (Q_A a qa h)
          · omega
        have hbP : ¬ P b := by
          intro hbP
          have haP := (toP _ _ hab hbP).1
          have := I.nojump a b (by omega) (XQ a qa) (XQ b qb) (XQ _ qc) hd (I.le a haP) (Plo b hbP)
          omega
        have hdK := hNJ a b (by omega) (XQ a qa) (XQ b qb) (XQ _ qc) hd haM (by omega)
        have qd : Q (3*b-2*a) := (Q_neg _ (by omega)).2 ⟨hSd, by omega⟩
        have x2 := toN _ _ hbc hbP (by omega)
        refine mkN _ _ hdP hcP qd qc (by omega) (by omega) ?_
        apply Classical.byContradiction
        intro hnd
        obtain ⟨f1, f2, f3, f4⟩ := fwd' _ _ _ _ s2 s3 x2.2.2 hnd
        rw [← s1.1] at f1
        have haP : ¬ P a := fun h => f1 (Or.inl ⟨a, h, rfl⟩)
        have hpa : bit k a = e k (cls k a) := np (split_symm s1) f2
        have hX := X4 a b (free_same f1 s1.1.symm)
        by_cases ha0 : 0 ≤ a
        · have ha1 : a ≠ 0 := fun h => haP (h ▸ I.zero)
          have haX := X1 a a (free_same f1 rfl) (Q_A a qa ha0)
          exact hφ k a b f1 s1 ⟨by omega, XQ a qa, XQ b qb, XQ _ qc, hd, by omega, by omega, haX,
            by omega, by omega⟩ hpa
        · have x1 := toN _ _ hab haP (by omega)
          rcases dig_lt hcN s1 x1.2.2 with y | y
          · exact y.1 hpa
          · exact y.2 (Or.inr f3)
  -- (I2)
  have I2' : ∀ a b k, lt' a b → split k a b → 0 ≤ 2*b-a → 0 ≤ 3*b-2*a → ¬ Q (2*b-a) →
      ¬ Q (3*b-2*a) → E' k (cls k a) = bit k b := by
    intro a b k hab s1 hc0 hd0 hcQ hdQ
    obtain ⟨s2, s3⟩ := split_ap s1
    have qa := (dom' _ _ hab).1
    have qb := (dom' _ _ hab).2
    show (if decl P L k (cls k a) then e k (cls k a) else !(e k (cls k a))) = bit k b
    by_cases hbP : P b
    · have x1 := toP _ _ hab hbP
      have ho : old P k (cls k a) :=
        ⟨a, b, x1.1, hbP, rfl, s1.1.symm, by rw [s1.2]; cases bit k a <;> simp⟩
      have hdc : decl P L k (cls k a) := Or.inl ⟨a, x1.1, rfl⟩
      rw [if_pos hdc]
      have h2 : e k (cls k a) = E k (cls k a) := prf_old ho
      rw [h2]
      exact I.I2 a b k x1.2 s1 hc0 hd0 (fun h => hcQ (PQ _ h)) (fun h => hdQ (PQ _ h))
    by_cases hb0 : 0 ≤ b
    · by_cases hdc : decl P L k (cls k a)
      · rw [if_pos hdc]
        apply Classical.byContradiction
        intro hne
        have hpb : bit k b ≠ e k (cls k b) := by rw [← s1.1]; exact fun h => hne h.symm
        have hpc := np s2 hpb
        apply hcQ
        right; left
        refine A_sat k b _ (Q_A b qb hb0) (by rw [← s1.1]; exact hdc) s2.1.symm hpb
          (by rw [hpc, s2.1]) hc0 ?_
        have : -K ≤ a := by
          by_cases haP : P a
          · exact Plo a haP
          · have := (toB _ _ hab haP hb0).2.1; omega
        omega
      · rw [if_neg hdc, s1.2]
        have haP : ¬ P a := fun h => hdc (Or.inl ⟨a, h, rfl⟩)
        rw [ltP_pref s1 (toB _ _ hab haP hb0).2.2]
    · have hb := (Q_neg b (by omega)).1 qb
      have hbK : K < -b := by
        apply Classical.byContradiction; intro h
        exact hbP ((I.neg _ (by omega)).2 ⟨hb.1, by omega⟩)
      have haP : ¬ P a := fun h => by have := Plo a h; omega
      have x1 := toN _ _ hab haP (by omega)
      by_cases hdc : decl P L k (cls k a)
      · rw [if_pos hdc]
        rcases dig_lt hcN s1 x1.2.2 with h | h
        · rw [s1.1]; exact (np s1 h.1).symm
        · exact absurd (Or.inl (by rw [← s1.1]; exact hdc)) h.2
      · rw [if_neg hdc]
        apply Classical.byContradiction
        intro hne
        have hpb : bit k b = e k (cls k b) := by
          rw [← s1.1]; revert hne; cases bit k b <;> cases e k (cls k a) <;> simp
        have hpa := pn (split_symm s1) hpb
        rcases dig_lt hcN s1 x1.2.2 with h | h
        · rcases h.2 with h | h
          · exact hdc h
          · apply hcQ
            right; left
            exact X2 a _ (free_same hdc (s1.1.trans s2.1).symm) hc0 (by omega)
        · exact hpa h.1
  refine ⟨Q, lt', E', M', K', ⟨dom', irr', trans', total', PQ _ I.zero, Q_neg, hNJ, ?_, by omega,
    hKK, I1', I2'⟩, hM'1, fun x h0 h1 => Or.inr (Or.inl (A_seed x h0 h1)), PQ, ?_, ?_⟩
  · intro x hx
    rcases hx with h | h | h
    · have := I.le x h; omega
    · exact hAM x h
    · omega
  · intro x y h; have := I.dom _ _ h; exact Or.inl ⟨this.1, this.2, h⟩
  · intro x y h hy; exact (toP x y h hy).2

structure StM (S : Int → Prop) where
  P : Int → Prop
  lt : Int → Int → Prop
  E : Nat → Int → Bool
  M : Int
  K : Int
  inv : InvM S P lt E M K

/-- the one-element start P = (0) -/
def startM (S : Int → Prop) : StM S where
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
    · intro a b _ _ _ _ _ h1 h2; omega
    · intro x hx; omega
    · omega
    · omega
    · intro _ _ h; exact h.elim
    · intro _ _ _ h; exact h.elim

/-- one state extends another -/
def ExtM {S} (s t : StM S) : Prop :=
  s.M + 1 ≤ t.M ∧ (∀ x, 0 ≤ x → x ≤ s.M+1 → t.P x) ∧ (∀ x, s.P x → t.P x) ∧
    (∀ x y, s.lt x y → t.lt x y) ∧ (∀ x y, t.lt x y → s.P y → s.lt x y)

/-- The order version. -/
theorem gap_orderM (S : Int → Prop) (L : Nat) (hC : ∀ m N : Int, ∃ T, N ≤ T ∧ NoJump S m T)
    (hO : ∀ r N : Int, ∃ K, N ≤ K ∧ GoodC S L r K) :
    ∃ r : Int → Int → Prop, (∀ x y, r x y → XS S x ∧ XS S y) ∧
      (∀ x y z, r x y → r y z → r x z) ∧ (∀ x, ¬ r x x) ∧
      (∀ x y, XS S x → XS S y → x ≠ y → r x y ∨ r y x) ∧
      (∀ x, XS S x → ∃ L : Int, ∀ y, r y x → -L ≤ y ∧ y ≤ L) ∧
      (∀ a b, r a b → r b (2*b-a) → XS S (3*b-2*a) → r (3*b-2*a) (2*b-a)) := by
  have hg := fun r => exists_pt (GoodC S L r) (hO r)
  let gp : Int → Int → Int := fun r => Classical.choose (hg r)
  have hgp := fun r => Classical.choose_spec (hg r)
  have ex : ∀ s : StM S, ∃ t : StM S, ExtM s t := by
    intro s
    obtain ⟨P', lt', E', M', K', h1, h2⟩ := stepM (gp := gp) hC (fun r => (hgp r).1)
      (fun r => (hgp r).2.1) (fun r => (hgp r).2.2) s.inv
    exact ⟨⟨P', lt', E', M', K', h1⟩, h2⟩
  let q : Nat → StM S := fun n => Nat.rec (startM S) (fun _ s => Classical.choose (ex s)) n
  have hq : ∀ n, ExtM (q n) (q (n+1)) := fun n => Classical.choose_spec (ex (q n))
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

/-- **Theorem M, case Bad(S) = ∅** (uniform form).  Suppose
    (C) for all m there are arbitrarily large T such that no decreasing 4AP of X_S jumps (m,T);
    (O) for some level L, every class mod 2^L has arbitrarily large good K.
    Then N₀ ∪ (−S) has a listing without a monotone 4AP. -/
theorem theorem_M (S : Int → Prop) (L : Nat) (hC : ∀ m N : Int, ∃ T, N ≤ T ∧ NoJump S m T)
    (hO : ∀ r N : Int, ∃ K, N ≤ K ∧ GoodC S L r K) :
    ∃ f : Nat → Int, IsListing f (fun x => 0 ≤ x ∨ S (-x)) ∧ ¬ HasMono4AP f := by
  obtain ⟨r, dom, trans, irr, total, bdd, clos⟩ := gap_orderM S L hC hO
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

end Gap

#print axioms Gap.theorem_M
