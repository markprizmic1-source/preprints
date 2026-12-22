/-
  Erdős #195, session 28, agent lean-1.  The gap theorem (s27/referee-gap/NOTES.md §1).
  Core Lean 4.14.0 only (no Mathlib). Main statement: `Gap.gap_theorem`; corollaries in section 9.
-/
open Classical

namespace Gap

/-! ## 1. Dyadic classes and bits -/

/-- residue class at level k -/
def cls (k : Nat) (x : Int) : Int := x % (2:Int)^k
/-- k-th 2-adic digit -/
noncomputable def bit (k : Nat) (x : Int) : Bool := decide ((x / (2:Int)^k) % 2 = 1)

theorem two_pow_pos (k : Nat) : (0:Int) < (2:Int)^k := by
  induction k with
  | zero => decide
  | succ n ih => rw [Int.pow_succ]; omega

theorem cls_zero (x y : Int) : cls 0 x = cls 0 y := by
  simp [cls, Int.emod_one]

theorem cls_succ_val (k : Nat) (x : Int) :
    cls (k+1) x = cls k x + (if bit k x = true then (2:Int)^k else 0) := by
  have hm := two_pow_pos k
  unfold cls bit
  rw [Int.pow_succ]
  generalize (2:Int)^k = m at *
  have h1 := Int.emod_add_ediv x m
  have h0 := Int.emod_nonneg x (b := m) (by omega)
  have h2 := Int.emod_lt_of_pos x hm
  generalize x % m = r at *
  generalize x / m = X at *
  have key : ∀ b : Int, (b = 0 ∨ b = 1) → X = 2 * (X/2) + b → x % (m*2) = r + m*b := by
    intro b hb hX
    have : x = (r + m*b) + (m*2) * (X/2) := by
      have e : m * X = m * 2 * (X/2) + m * b := by
        conv => lhs; rw [hX]
        rw [Int.mul_add, Int.mul_assoc]
      omega
    rw [this, Int.add_mul_emod_self_left]
    apply Int.emod_eq_of_lt
    · rcases hb with h | h <;> subst h <;> simp <;> omega
    · rcases hb with h | h <;> subst h <;> simp <;> omega
  by_cases hp : X % 2 = 1
  · rw [key 1 (Or.inr rfl) (by omega)]; simp [hp]
  · rw [key 0 (Or.inl rfl) (by omega)]; simp [hp]

theorem cls_succ (k : Nat) (x y : Int) :
    cls (k+1) x = cls (k+1) y ↔ cls k x = cls k y ∧ bit k x = bit k y := by
  have hm := two_pow_pos k
  rw [cls_succ_val, cls_succ_val]
  have a1 := Int.emod_nonneg x (b := (2:Int)^k) (by omega)
  have a2 := Int.emod_lt_of_pos x hm
  have b1 := Int.emod_nonneg y (b := (2:Int)^k) (by omega)
  have b2 := Int.emod_lt_of_pos y hm
  change 0 ≤ cls k x at a1
  change cls k x < _ at a2
  change 0 ≤ cls k y at b1
  change cls k y < _ at b2
  cases bit k x <;> cases bit k y <;> simp <;> omega

theorem cls_mono {j k : Nat} (h : j ≤ k) {x y : Int} (e : cls k x = cls k y) : cls j x = cls j y := by
  induction h with
  | refl => exact e
  | step _ ih => exact ih ((cls_succ _ x y).1 e).1

theorem odd_part : ∀ (n : Nat) (δ : Int), δ ≠ 0 → δ.natAbs ≤ n →
    ∃ (k : Nat) (q : Int), δ = (2:Int)^k * (2*q+1) := by
  intro n
  induction n with
  | zero => intro δ h h'; omega
  | succ n ih =>
    intro δ h h'
    by_cases hp : δ % 2 = 1
    · exact ⟨0, δ/2, by simp; omega⟩
    · obtain ⟨k, q, hq⟩ := ih (δ/2) (by omega) (by omega)
      refine ⟨k+1, q, ?_⟩
      have : (2:Int)^(k+1) * (2*q+1) = 2 * ((2:Int)^k * (2*q+1)) := by
        rw [Int.pow_succ, Int.mul_comm ((2:Int)^k) 2, Int.mul_assoc]
      omega

/-- one step by δ = 2^k·odd keeps the class at level k and flips the bit -/
theorem step_bit (k : Nat) (q a b : Int) (h : b = a + (2:Int)^k * (2*q+1)) :
    cls k b = cls k a ∧ bit k b = !bit k a := by
  have hm := two_pow_pos k
  subst h
  unfold cls bit
  refine ⟨Int.add_mul_emod_self_left _ _ _, ?_⟩
  rw [Int.add_mul_ediv_left _ _ (by omega)]
  by_cases hp : (a / 2^k) % 2 = 1
  · have : ¬ ((a / 2^k + (2*q+1)) % 2 = 1) := by omega
    simp [hp, this]
  · have : (a / 2^k + (2*q+1)) % 2 = 1 := by omega
    simp [hp, this]

/-- a,b split at level k -/
def split (k : Nat) (a b : Int) : Prop := cls k a = cls k b ∧ bit k b = !bit k a

/-- all consecutive pairs of an AP split at the same node -/
theorem ap_split {a b : Int} (h : a ≠ b) : ∃ k, split k a b ∧ split k b (2*b-a) ∧
    split k (2*b-a) (3*b-2*a) := by
  obtain ⟨k, q, hq⟩ := odd_part (b-a).natAbs (b-a) (by omega) (Nat.le_refl _)
  have h1 := step_bit k q a b (by omega)
  have h2 := step_bit k q b (2*b-a) (by omega)
  have h3 := step_bit k q (2*b-a) (3*b-2*a) (by omega)
  exact ⟨k, ⟨h1.1.symm, h1.2⟩, ⟨h2.1.symm, h2.2⟩, ⟨h3.1.symm, h3.2⟩⟩

theorem split_ap {k : Nat} {a b : Int} (h : split k a b) :
    split k b (2*b-a) ∧ split k (2*b-a) (3*b-2*a) := by
  have hne : a ≠ b := by
    intro e; subst e
    have := h.2
    cases hb : bit k a <;> simp [hb] at this
  obtain ⟨k', h1, h2, h3⟩ := ap_split hne
  have : k = k' := by
    rcases Nat.lt_trichotomy k k' with hl | he | hl
    · have := ((cls_succ k a b).1 (cls_mono hl h1.1)).2
      rw [h.2] at this; cases hb : bit k a <;> simp [hb] at this
    · exact he
    · have := ((cls_succ k' a b).1 (cls_mono hl h.1)).2
      rw [h1.2] at this; cases hb : bit k' a <;> simp [hb] at this
  subst this
  exact ⟨h2, h3⟩

theorem bnot_ne {a b : Bool} : a = !b ↔ a ≠ b := by cases a <;> cases b <;> simp

/-! ## 2. Lexicographic orders from digit functions -/

def lex (d : Nat → Int → Nat) (x y : Int) : Prop :=
  ∃ k, (∀ j, j < k → d j x = d j y) ∧ d k x < d k y

theorem lex_irr (d) (x : Int) : ¬ lex d x x := by
  intro ⟨k, _, h⟩; omega

theorem lex_trans (d) {x y z : Int} (h1 : lex d x y) (h2 : lex d y z) : lex d x z := by
  obtain ⟨k, a1, a2⟩ := h1
  obtain ⟨l, b1, b2⟩ := h2
  rcases Nat.lt_trichotomy k l with h | h | h
  · exact ⟨k, fun j hj => (a1 j hj).trans (b1 j (by omega)), by have := b1 k h; omega⟩
  · subst h; exact ⟨k, fun j hj => (a1 j hj).trans (b1 j hj), by omega⟩
  · exact ⟨l, fun j hj => (a1 j (by omega)).trans (b1 j hj), by have := a1 l h; omega⟩

theorem least_nat (p : Nat → Prop) : ∀ n, p n → ∃ m, p m ∧ m ≤ n ∧ ∀ j, j < m → ¬ p j := by
  intro n
  induction n using Nat.strongRecOn with
  | ind n ih =>
    intro hn
    by_cases h : ∃ j, j < n ∧ p j
    · obtain ⟨j, hj, hp⟩ := h
      obtain ⟨m, h1, h2, h3⟩ := ih j hj hp
      exact ⟨m, h1, by omega, h3⟩
    · exact ⟨n, hn, Nat.le_refl _, fun j hj hp => h ⟨j, hj, hp⟩⟩

theorem lex_total (d) {x y : Int} (h : ∃ k, d k x ≠ d k y) : lex d x y ∨ lex d y x := by
  obtain ⟨n, hn⟩ := h
  obtain ⟨m, h1, _, h3⟩ := least_nat (fun k => d k x ≠ d k y) n hn
  have h3' : ∀ j, j < m → d j x = d j y := fun j hj => Classical.byContradiction (h3 j hj)
  rcases Nat.lt_or_gt_of_ne h1 with h | h
  · exact Or.inl ⟨m, h3', h⟩
  · exact Or.inr ⟨m, fun j hj => (h3' j hj).symm, h⟩

/-- the tree digit: preferred child 1; the other child 0 (first) or 2 (last) according to `lw` -/
noncomputable def dig (e : Nat → Int → Bool) (lw : Nat → Int → Prop) (k : Nat) (x : Int) : Nat :=
  if bit k x = e k (cls k x) then 1 else if lw k x then 0 else 2

/-- compatibility of `lw` with the tree -/
def Compat (lw : Nat → Int → Prop) : Prop :=
  ∀ j k x y, j < k → cls (j+1) x = cls (j+1) y → lw j x → ¬ lw j y → lw k x ∧ ¬ lw k y

theorem split_ne {x y : Int} (h : x ≠ y) : ∃ k, split k x y :=
  let ⟨k, h, _⟩ := ap_split h; ⟨k, h⟩

/-- The order between two elements splitting at level k is decided by `lw` of the
    non-preferred one. -/
theorem ord_dig {e lw} (hc : Compat lw) {k : Nat} {x y : Int} (hs : split k x y)
    (hx : bit k x = e k (cls k x)) :
    (lw k y → lex (dig e lw) y x) ∧ (¬ lw k y → lex (dig e lw) x y) := by
  have hy : bit k y ≠ e k (cls k y) := by
    rw [← hs.1, ← hx, hs.2]; cases bit k x <;> simp
  have hdx : dig e lw k x = 1 := by simp [dig, hx]
  obtain ⟨m, h1, hmk, h3⟩ := least_nat (fun j => dig e lw j x ≠ dig e lw j y) k (by
    show dig e lw k x ≠ dig e lw k y
    rw [hdx]; unfold dig; rw [if_neg hy]; split <;> omega)
  have h3' : ∀ j, j < m → dig e lw j x = dig e lw j y := fun j hj => Classical.byContradiction (h3 j hj)
  have h3'' : ∀ j, j < m → dig e lw j y = dig e lw j x := fun j hj => (h3' j hj).symm
  by_cases hm : m = k
  · subst hm
    refine ⟨fun hl => ⟨m, h3'', ?_⟩, fun hl => ⟨m, h3', ?_⟩⟩
    · rw [hdx]; simp [dig, hy, hl]
    · rw [hdx]; simp [dig, hy, hl]
  · have hlt : m < k := by omega
    have hcs : cls (m+1) x = cls (m+1) y := cls_mono hlt hs.1
    have hcb := (cls_succ m x y).1 hcs
    have hb : bit m x ≠ e m (cls m x) := by
      intro hb; apply h1
      have hb' : bit m y = e m (cls m y) := by rw [← hcb.1, ← hcb.2]; exact hb
      simp [dig, hb, hb']
    have hb' : bit m y ≠ e m (cls m y) := by rw [← hcb.1, ← hcb.2]; exact hb
    by_cases lx : lw m x <;> by_cases ly : lw m y
    · exfalso; apply h1; simp [dig, hb, hb', lx, ly]
    · have := hc m k x y hlt hcs lx ly
      exact ⟨fun hl => absurd hl this.2, fun _ => ⟨m, h3', by simp [dig, hb, hb', lx, ly]⟩⟩
    · have := hc m k y x hlt hcs.symm ly lx
      exact ⟨fun _ => ⟨m, h3'', by simp [dig, hb, hb', lx, ly]⟩, fun hl => absurd this.1 hl⟩
    · exfalso; apply h1; simp [dig, hb, hb', lx, ly]

theorem split_symm {k x y} (h : split k x y) : split k y x :=
  ⟨h.1.symm, by rw [h.2]; simp⟩

theorem dig_total {e lw} (hc : Compat lw) {x y : Int} (h : x ≠ y) :
    lex (dig e lw) x y ∨ lex (dig e lw) y x := by
  obtain ⟨k, hs⟩ := split_ne h
  by_cases hx : bit k x = e k (cls k x)
  · by_cases hl : lw k y
    · exact Or.inr ((ord_dig hc hs hx).1 hl)
    · exact Or.inl ((ord_dig hc hs hx).2 hl)
  · have hy : bit k y = e k (cls k y) := by
      rw [← hs.1, hs.2]; revert hx; cases bit k x <;> cases e k (cls k x) <;> simp
    by_cases hl : lw k x
    · exact Or.inl ((ord_dig hc (split_symm hs) hy).1 hl)
    · exact Or.inr ((ord_dig hc (split_symm hs) hy).2 hl)

theorem lex_asymm (d) {x y : Int} (h1 : lex d x y) (h2 : lex d y x) : False :=
  lex_irr d x (lex_trans d h1 h2)

/-- what x < y says at the splitting node -/
theorem dig_lt {e lw} (hc : Compat lw) {k : Nat} {x y : Int} (hs : split k x y)
    (h : lex (dig e lw) x y) :
    (bit k x ≠ e k (cls k x) ∧ lw k x) ∨ (bit k x = e k (cls k x) ∧ ¬ lw k y) := by
  by_cases hx : bit k x = e k (cls k x)
  · right
    exact ⟨hx, fun hl => lex_asymm _ h ((ord_dig hc hs hx).1 hl)⟩
  · left
    have hy : bit k y = e k (cls k y) := by
      rw [← hs.1, hs.2]; revert hx; cases bit k x <;> cases e k (cls k x) <;> simp
    exact ⟨hx, Classical.byContradiction fun hl =>
      lex_asymm _ h ((ord_dig hc (split_symm hs) hy).2 hl)⟩

/-! ## 3. Nodes of a set P, and the working preference -/

def meets (P : Int → Prop) (k : Nat) (r : Int) : Prop := ∃ p, P p ∧ cls k p = r
def old (P : Int → Prop) (k : Nat) (r : Int) : Prop :=
  ∃ p q, P p ∧ P q ∧ cls k p = r ∧ cls k q = r ∧ bit k p ≠ bit k q
noncomputable def pe (P : Int → Prop) (E : Nat → Int → Bool) (k : Nat) (r : Int) : Bool :=
  if old P k r then E k r else decide (∃ p, P p ∧ cls k p = r ∧ bit k p = true)

theorem pe_old {P E k r} (h : old P k r) : pe P E k r = E k r := by simp [pe, h]

theorem pe_new {P E k r p} (h : ¬ old P k r) (hp : P p) (hr : cls k p = r) :
    pe P E k r = bit k p := by
  rw [pe, if_neg h]
  cases hb : bit k p with
  | true => simp; exact ⟨p, hp, hr, hb⟩
  | false =>
    simp only [decide_eq_false_iff_not]
    intro ⟨q, hq, hqr, hqb⟩
    exact h ⟨p, q, hp, hq, hr, hqr, by simp [hb, hqb]⟩

theorem meets_mono {P : Int → Prop} {j k : Nat} (h : j ≤ k) {x : Int}
    (hm : meets P k (cls k x)) : meets P j (cls j x) :=
  let ⟨p, hp, hr⟩ := hm; ⟨p, hp, cls_mono h hr⟩

/-- both children of an old node are met -/
theorem old_meets {P k} {x : Int} (h : old P k (cls k x)) : meets P (k+1) (cls (k+1) x) := by
  obtain ⟨p, q, hp, hq, h1, h2, h3⟩ := h
  by_cases hb : bit k p = bit k x
  · exact ⟨p, hp, (cls_succ k p x).2 ⟨h1, hb⟩⟩
  · refine ⟨q, hq, (cls_succ k q x).2 ⟨h2, ?_⟩⟩
    revert h3 hb; cases bit k p <;> cases bit k q <;> cases bit k x <;> simp

/-- the non-preferred child of a node that is not old is P-free -/
theorem new_free {P E k} {x : Int} (h : ¬ old P k (cls k x)) (hx : bit k x ≠ pe P E k (cls k x)) :
    ¬ meets P (k+1) (cls (k+1) x) := by
  intro ⟨p, hp, hr⟩
  have := (cls_succ k p x).1 hr
  rw [pe_new h hp this.1] at hx
  exact hx this.2.symm

/-- last level met -/
theorem last_level {P : Int → Prop} {x : Int} (h0 : meets P 0 (cls 0 x)) :
    ∀ k, ¬ meets P (k+1) (cls (k+1) x) →
      ∃ j, j ≤ k ∧ meets P j (cls j x) ∧ ¬ meets P (j+1) (cls (j+1) x) := by
  intro k
  induction k with
  | zero => intro h; exact ⟨0, Nat.le_refl _, h0, h⟩
  | succ k ih =>
    intro h
    by_cases h' : meets P (k+1) (cls (k+1) x)
    · exact ⟨k+1, Nat.le_refl _, h', h⟩
    · obtain ⟨j, hj, h1⟩ := ih h'
      exact ⟨j, by omega, h1⟩

/-! ## 4. The gap function -/

/-- the open interval (K,2K) misses S -/
def GapAt (S : Int → Prop) (K : Int) : Prop := ∀ s, S s → ¬ (K < s ∧ s < 2*K)

theorem least_int (p : Int → Prop) (y : Int) (h : ∃ K, y ≤ K ∧ p K) :
    ∃ K, y ≤ K ∧ p K ∧ ∀ K', y ≤ K' → p K' → K ≤ K' := by
  obtain ⟨K, h1, h2⟩ := h
  obtain ⟨m, a, _, c⟩ := least_nat (fun n => p (y + n)) (K-y).toNat (by
    show p (y + ((K-y).toNat : Int))
    have : y + ((K-y).toNat : Int) = K := by omega
    rw [this]; exact h2)
  refine ⟨y + m, by omega, a, ?_⟩
  intro K' h1' h2'
  apply Classical.byContradiction
  intro hc
  apply c (K'-y).toNat (by omega)
  show p (y + ((K'-y).toNat : Int))
  have : y + ((K'-y).toNat : Int) = K' := by omega
  rw [this]; exact h2'

theorem exists_gap (S : Int → Prop) (G : ∀ N : Int, ∃ K, N ≤ K ∧ GapAt S K) :
    ∃ gap : Int → Int, (∀ y, y ≤ gap y) ∧ (∀ y, GapAt S (gap y)) ∧
      (∀ x y, x ≤ gap y → gap x ≤ gap y) := by
  have h : ∀ y, ∃ K, y ≤ K ∧ GapAt S K ∧ ∀ K', y ≤ K' → GapAt S K' → K ≤ K' :=
    fun y => least_int _ y (G y)
  refine ⟨fun y => Classical.choose (h y), fun y => (Classical.choose_spec (h y)).1,
    fun y => (Classical.choose_spec (h y)).2.1, fun x y hxy => ?_⟩
  exact (Classical.choose_spec (h x)).2.2 _ hxy (Classical.choose_spec (h y)).2.1

/-! ## 5. The closure A and its finiteness -/

inductive Cl (P : Int → Prop) (E : Nat → Int → Bool) (gap : Int → Int) (M K : Int) : Int → Prop
  | seed (x : Int) : 0 ≤ x → x ≤ M + 1 → Cl P E gap M K x
  | sat (k : Nat) (y x : Int) : Cl P E gap M K y → old P k (cls k y) → cls k x = cls k y →
      bit k y ≠ pe P E k (cls k y) → bit k x = pe P E k (cls k y) → 0 ≤ x → x ≤ 2*y + K →
      Cl P E gap M K x
  | fill (k : Nat) (y x : Int) : Cl P E gap M K y → meets P k (cls k y) → cls k x = cls k y →
      ¬ meets P (k+1) (cls (k+1) x) → 0 ≤ x → x ≤ gap y → Cl P E gap M K x

theorem Cl.nonneg {P E gap M K x} (h : Cl P E gap M K x) : 0 ≤ x := by
  cases h <;> assumption

/-- digit of the potential -/
noncomputable def vd (P : Int → Prop) (E : Nat → Int → Bool) (k : Nat) (x : Int) : Nat :=
  if old P k (cls k x) ∧ bit k x ≠ pe P E k (cls k x) then 1 else 0
noncomputable def pot (P : Int → Prop) (E : Nat → Int → Bool) : Nat → Int → Nat
  | 0, _ => 0
  | k+1, x => 2 * pot P E k x + vd P E k x

theorem vd_le (P E k x) : vd P E k x ≤ 1 := by unfold vd; split <;> omega

theorem pot_congr (P E) : ∀ (k : Nat) (x y : Int), cls k x = cls k y → pot P E k x = pot P E k y := by
  intro k
  induction k with
  | zero => intros; rfl
  | succ k ih =>
    intro x y h
    have := (cls_succ k x y).1 h
    simp only [pot, vd]
    rw [ih x y this.1, this.1, this.2]

theorem pot_lt (P E) (x : Int) : ∀ k, pot P E k x < 2^k := by
  intro k
  induction k with
  | zero => simp [pot]
  | succ k ih => have := vd_le P E k x; simp only [pot]; rw [Nat.pow_succ]; omega

theorem pot_sat {P E k} {x y : Int} (ho : old P k (cls k y)) (hc : cls k x = cls k y)
    (hy : bit k y ≠ pe P E k (cls k y)) (hx : bit k x = pe P E k (cls k y)) :
    ∀ n, k < n → pot P E n x < pot P E n y := by
  intro n hn
  induction hn with
  | refl =>
    simp only [pot]
    rw [pot_congr P E k x y hc]
    have h1 : vd P E k x = 0 := by unfold vd; rw [hc]; simp [hx]
    have h2 : vd P E k y = 1 := by unfold vd; simp [hy, ho]
    omega
  | step _ ih =>
    rename_i m _
    have := vd_le P E m x
    simp only [pot]; omega

theorem pot_fill {P E k} {x y : Int} (hc : cls k x = cls k y)
    (hf : ¬ meets P (k+1) (cls (k+1) x)) : ∀ n, pot P E n x ≤ pot P E n y := by
  intro n
  induction n with
  | zero => simp [pot]
  | succ n ih =>
    by_cases h : n + 1 ≤ k
    · exact Nat.le_of_eq (pot_congr P E _ x y (cls_mono h hc))
    · have h1 : vd P E n x = 0 := by
        unfold vd
        rw [if_neg]
        intro ⟨ho, _⟩
        exact hf (meets_mono (by omega) (old_meets ho))
      simp only [pot]; omega

/-- iterated bound -/
def itb (gap : Int → Int) (M K : Int) : Nat → Int
  | 0 => gap (M+1)
  | n+1 => gap (2 * itb gap M K n + K)

theorem Cl_bounded {P E gap M K} (hM : 0 ≤ M) (hK : 0 ≤ K)
    (g1 : ∀ y, y ≤ gap y) (g3 : ∀ x y, x ≤ gap y → gap x ≤ gap y)
    (D : Nat) (hD : ∀ k r, old P k r → k < D) :
    ∃ L, ∀ x, Cl P E gap M K x → x ≤ L := by
  have pos : ∀ n, 0 ≤ itb gap M K n := by
    intro n
    induction n with
    | zero => have := g1 (M+1); simp only [itb]; omega
    | succ n ih => have := g1 (2 * itb gap M K n + K); simp only [itb]; omega
  have mono1 : ∀ n, itb gap M K n ≤ itb gap M K (n+1) := by
    intro n; have := g1 (2 * itb gap M K n + K); have := pos n; simp only [itb]; omega
  have mono : ∀ m n, m ≤ n → itb gap M K m ≤ itb gap M K n := by
    intro m n h
    induction h with
    | refl => exact Int.le_refl _
    | step _ ih => exact Int.le_trans ih (mono1 _)
  have idem : ∀ n x, x ≤ itb gap M K n → gap x ≤ itb gap M K n := by
    intro n x h; cases n <;> exact g3 _ _ h
  have main : ∀ x, Cl P E gap M K x → x ≤ itb gap M K (2^D - pot P E D x) := by
    intro x h
    induction h with
    | seed x h0 h1 =>
      have := mono 0 (2^D - pot P E D x) (Nat.zero_le _)
      have h2 := g1 (M+1)
      simp only [itb] at this; omega
    | sat k y x _ ho hc hy hx h0 h1 ih =>
      have hp := pot_sat ho hc hy hx D (hD _ _ ho)
      have hl := pot_lt P E y D
      have := mono (2^D - pot P E D y + 1) (2^D - pot P E D x) (by omega)
      have h3 := g1 (2 * itb gap M K (2^D - pot P E D y) + K)
      simp only [itb] at this; omega
    | fill k y x _ hm hc hf h0 h1 ih =>
      have hp := pot_fill (E := E) hc hf D
      have := mono (2^D - pot P E D y) (2^D - pot P E D x) (by omega)
      have := idem _ _ ih
      omega
  exact ⟨itb gap M K (2^D), fun x h => Int.le_trans (main x h) (mono _ _ (Nat.sub_le _ _))⟩

theorem lt_two_pow' (k : Nat) : (k:Int) < (2:Int)^k := by
  induction k with
  | zero => decide
  | succ n ih => rw [Int.pow_succ]; omega

/-- only finitely many levels are old when P is bounded -/
theorem old_bounded {P : Int → Prop} {M K : Int} (h : ∀ x, P x → -K ≤ x ∧ x ≤ M) :
    ∃ D : Nat, ∀ k r, old P k r → k < D := by
  refine ⟨(M+K+1).toNat, ?_⟩
  intro k r ⟨p, q, hp, hq, h1, h2, h3⟩
  have a1 := h p hp
  have a2 := h q hq
  have hk := lt_two_pow' k
  have hne : p ≠ q := by intro e; subst e; exact h3 rfl
  have e1 := Int.emod_add_ediv p ((2:Int)^k)
  have e2 := Int.emod_add_ediv q ((2:Int)^k)
  unfold cls at h1 h2
  rw [h1] at e1; rw [h2] at e2
  generalize p / (2:Int)^k = X at *
  generalize q / (2:Int)^k = Y at *
  have hmul : (2:Int)^k * (X - Y) = p - q := by rw [Int.mul_sub]; omega
  have hge : (2:Int)^k ≤ (p-q).natAbs := by
    rcases Int.lt_trichotomy X Y with h | h | h
    · have := Int.mul_le_mul_of_nonneg_left (show (1:Int) ≤ Y - X by omega) (show 0 ≤ (2:Int)^k by omega)
      rw [Int.mul_sub] at this hmul; omega
    · subst h; simp at hmul; omega
    · have := Int.mul_le_mul_of_nonneg_left (show (1:Int) ≤ X - Y by omega) (show 0 ≤ (2:Int)^k by omega)
      omega
  omega

/-! ## 6. The invariant and the extension step -/

/-- the set N₀ ∪ (−S) -/
def XS (S : Int → Prop) (x : Int) : Prop := 0 ≤ x ∨ S (-x)

/-- State of the construction: a finite set P with a strict total order, old-node preferences E,
    a bound M for the nonnegative part and a threshold K for the negative part. -/
structure Inv (S : Int → Prop) (P : Int → Prop) (lt : Int → Int → Prop)
    (E : Nat → Int → Bool) (M K : Int) : Prop where
  dom : ∀ x y, lt x y → P x ∧ P y
  irr : ∀ x, ¬ lt x x
  trans : ∀ x y z, lt x y → lt y z → lt x z
  total : ∀ x y, P x → P y → x ≠ y → lt x y ∨ lt y x
  zero : P 0
  neg : ∀ x, x < 0 → (P x ↔ S (-x) ∧ -x ≤ K)
  gapK : GapAt S K
  le : ∀ x, P x → x ≤ M
  M0 : 0 ≤ M
  MK : 2*M ≤ K
  /-- (I1): a ≺ b ≺ c in P, fourth term d in X_S, then d ≺ c -/
  I1 : ∀ a b, lt a b → lt b (2*b-a) → XS S (3*b-2*a) → lt (3*b-2*a) (2*b-a)
  /-- (I2): pending nonnegative pairs have the later element in the E-child -/
  I2 : ∀ a b k, lt a b → split k a b → 0 ≤ 2*b-a → 0 ≤ 3*b-2*a → ¬ P (2*b-a) → ¬ P (3*b-2*a) →
    E k (cls k a) = bit k b

/-- condition (A) -/
def CondA (S : Int → Prop) : Prop :=
  ∀ s1 s2 s3, S s1 → S s2 → S s3 → s1 < s2 → s1 + s3 = 2*s2 → ¬ 2*s1 ≤ s2

theorem compat_false : Compat (fun _ _ => False) := by
  intro _ _ _ _ _ _ h; exact h.elim

theorem compat_low (P : Int → Prop) (low : Int → Prop) :
    Compat (fun k x => meets P (k+1) (cls (k+1) x) ∨ low x) := by
  intro j k x y hjk hc h1 h2
  have hy : ¬ meets P (j+1) (cls (j+1) y) := fun h => h2 (Or.inl h)
  have hly : ¬ low y := fun h => h2 (Or.inr h)
  have hx : low x := by
    rcases h1 with h | h
    · rw [hc] at h; exact absurd h hy
    · exact h
  refine ⟨Or.inr hx, ?_⟩
  intro h
  rcases h with h | h
  · exact hy (meets_mono (by omega) h)
  · exact hly h

/-- tree order `<_e` used for the nonnegative part of a block -/
noncomputable def ltB (P : Int → Prop) (E : Nat → Int → Bool) : Int → Int → Prop :=
  lex (dig (pe P E) (fun _ _ => False))

theorem ltB_pref {P E k x y} (hs : split k x y) (h : ltB P E x y) :
    bit k x = pe P E k (cls k x) := by
  rcases dig_lt compat_false hs h with h | h
  · exact h.2.elim
  · exact h.1

theorem ltB_of_pref {P E k x y} (hs : split k x y) (h : bit k x = pe P E k (cls k x)) :
    ltB P E x y := (ord_dig compat_false hs h).2 (fun h => h)

/-- order of the negative part of a block -/
noncomputable def lwN (P : Int → Prop) (low : Int → Prop) (k : Nat) (x : Int) : Prop :=
  meets P (k+1) (cls (k+1) x) ∨ low x
noncomputable def ltN (P : Int → Prop) (E : Nat → Int → Bool) (low : Int → Prop) :
    Int → Int → Prop := lex (dig (pe P E) (lwN P low))

/-- "s ≤ Z(h)" where h is the last met node on the path of x = −s -/
def lowP (P A : Int → Prop) (gap : Int → Int) (x : Int) : Prop :=
  ∃ j y, A y ∧ meets P j (cls j x) ∧ ¬ meets P (j+1) (cls (j+1) x) ∧ cls j y = cls j x ∧
    -x ≤ gap y

/-- order of the extended state: P, then new nonnegatives, then new negatives -/
def ext (P Q : Int → Prop) (lt lB lN : Int → Int → Prop) (x y : Int) : Prop :=
  (P x ∧ P y ∧ lt x y) ∨ (P x ∧ ¬ P y ∧ Q y) ∨
  (¬ P x ∧ ¬ P y ∧ Q x ∧ Q y ∧ 0 ≤ x ∧ y < 0) ∨
  (¬ P x ∧ ¬ P y ∧ Q x ∧ Q y ∧ 0 ≤ x ∧ 0 ≤ y ∧ lB x y) ∨
  (¬ P x ∧ ¬ P y ∧ Q x ∧ Q y ∧ x < 0 ∧ y < 0 ∧ lN x y)

theorem not_split_pref {k x y} {P : Int → Prop} {E} (hs : split k x y)
    (h : bit k x ≠ pe P E k (cls k x)) : bit k y = pe P E k (cls k y) := by
  rw [← hs.1, hs.2]; revert h; cases bit k x <;> cases pe P E k (cls k x) <;> simp

theorem split_pref_not {k x y} {P : Int → Prop} {E} (hs : split k x y)
    (h : bit k x = pe P E k (cls k x)) : bit k y ≠ pe P E k (cls k y) := by
  rw [← hs.1, hs.2]; revert h; cases bit k x <;> cases pe P E k (cls k x) <;> simp

theorem step {S : Int → Prop} (hA : CondA S) {gap : Int → Int}
    (g1 : ∀ y, y ≤ gap y) (g2 : ∀ y, GapAt S (gap y)) (g3 : ∀ x y, x ≤ gap y → gap x ≤ gap y)
    {P lt E M K} (I : Inv S P lt E M K) :
    ∃ P' lt' E' M' K', Inv S P' lt' E' M' K' ∧ M + 1 ≤ M' ∧ (∀ x, 0 ≤ x → x ≤ M+1 → P' x) ∧
      (∀ x, P x → P' x) ∧ (∀ x y, lt x y → lt' x y) ∧ (∀ x y, lt' x y → P y → lt x y) := by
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
  obtain ⟨K', hKK, gK'⟩ : ∃ K' : Int, 2*M' ≤ K' ∧ GapAt S K' := ⟨gap (2*M'), g1 _, g2 _⟩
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
        exact hA _ _ _ hSc.1 hb.1 ha.1 (by omega) (by omega) (by omega)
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
          exfalso
          exact hA _ _ _ hb.1 hSc.1 hSd (by omega) (by omega) (by omega)
        · -- four negatives
          have ha := (Q_neg a (by omega)).1 qa
          have hAinc := hA _ _ _ ha.1 hb.1 hSc.1
          have hAdec := hA _ _ _ hSd hSc.1 hb.1
          have k1 := I.gapK _ ha.1
          have k2 := I.gapK _ hb.1
          have k3 := I.gapK _ hSc.1
          have k4 := I.gapK _ hSd
          have l3 := gK' _ hSc.1
          have l4 := gK' _ hSd
          have hdK : -(3*b-2*a) ≤ K' := by omega
          have hdK2 : K < -(3*b-2*a) := by omega
          have haK2 : K < -a := by omega
          have hbK2 : K < -b := by omega
          have qd : Q (3*b-2*a) := (Q_neg _ (by omega)).2 ⟨hSd, hdK⟩
          have nP : ∀ x, x < 0 → K < -x → ¬ P x := fun x h h' hp => by
            have := ((I.neg x h).1 hp).2; omega
          have x1 := toN _ _ hab (nP a (by omega) haK2) (by omega)
          have x2 := toN _ _ hbc (nP b (by omega) hbK2) (by omega)
          have y1 := dig_lt hcN s1 x1.2.2
          have y2 := dig_lt hcN s2 x2.2.2
          have : bit k b = pe P E k (cls k b) ∧ ¬ lwN P low k (2*b-a) := by
            rcases y1 with y1 | y1
            · rcases y2 with y2 | y2
              · exact absurd (not_split_pref s1 y1.1) y2.1
              · exact y2
            · rcases y2 with y2 | y2
              · exact absurd y2.2 y1.2
              · exact y2
          have hpc := split_pref_not (P := P) (E := E) s2 this.1
          have hpd := not_split_pref (P := P) (E := E) s3 hpc
          exact mkN _ _ (nP _ (by omega) hdK2) hcP qd qc (by omega) (by omega)
            ((ord_dig hcN (split_symm s3) hpd).2 this.2)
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
  refine ⟨Q, lt', E', M', K', ⟨dom', irr', trans', total', PQ _ I.zero, Q_neg, gK', ?_, by omega,
    hKK, I1', I2'⟩, hM'1, fun x h0 h1 => Or.inr (Or.inl (Cl.seed x h0 h1)), PQ, ?_, ?_⟩
  · intro x hx
    rcases hx with h | h | h
    · have := I.le x h; omega
    · exact hAM x h
    · omega
  · intro x y h; have := I.dom _ _ h; exact Or.inl ⟨this.1, this.2, h⟩
  · intro x y h hy; exact (toP x y h hy).2

/-! ## 7. From an order with finite initial segments to a listing -/

theorem exists_first {r : Int → Int → Prop} {X : Int → Prop}
    (trans : ∀ x y z, r x y → r y z → r x z) (irr : ∀ x, ¬ r x x)
    (total : ∀ x y, X x → X y → x ≠ y → r x y ∨ r y x)
    (bdd : ∀ x, X x → ∃ L : Int, ∀ y, r y x → -L ≤ y ∧ y ≤ L)
    (p : Int → Prop) (hp : ∀ x, p x → X x) (x0 : Int) (h0 : p x0) :
    ∃ m, p m ∧ ∀ y, p y → y ≠ m → r m y := by
  obtain ⟨L, hL⟩ := bdd x0 (hp _ h0)
  have main : ∀ n : Nat, ∃ m, p m ∧ (m = x0 ∨ r m x0) ∧
      ∀ y, p y → -L ≤ y → y < -L + n → ¬ r y m := by
    intro n
    induction n with
    | zero => exact ⟨x0, h0, Or.inl rfl, fun y _ h1 h2 => by omega⟩
    | succ n ih =>
      obtain ⟨m, h1, h2, h3⟩ := ih
      by_cases h : p (-L + n) ∧ r (-L + n) m
      · refine ⟨-L + n, h.1, Or.inr ?_, ?_⟩
        · rcases h2 with e | e
          · rw [← e]; exact h.2
          · exact trans _ _ _ h.2 e
        · intro y py a b hr
          by_cases e : y = -L + n
          · subst e; exact irr _ hr
          · exact h3 y py a (by omega) (trans _ _ _ hr h.2)
      · refine ⟨m, h1, h2, ?_⟩
        intro y py a b hr
        by_cases e : y = -L + n
        · subst e; exact h ⟨py, hr⟩
        · exact h3 y py a (by omega) hr
  obtain ⟨m, h1, h2, h3⟩ := main (2*L+1).toNat
  refine ⟨m, h1, ?_⟩
  intro y py hne
  rcases total m y (hp _ h1) (hp _ py) (fun e => hne e.symm) with h | h
  · exact h
  · exfalso
    have : r y x0 := by
      rcases h2 with e | e
      · rw [← e]; exact h
      · exact trans _ _ _ h e
    have := hL y this
    exact h3 y py (by omega) (by omega) h

noncomputable def firstOf (r : Int → Int → Prop) (p : Int → Prop) : Int :=
  if h : ∃ m, p m ∧ ∀ y, p y → y ≠ m → r m y then Classical.choose h else 0

/-- the first n elements -/
noncomputable def Fst (r : Int → Int → Prop) (X : Int → Prop) : Nat → Int → Prop
  | 0 => fun _ => False
  | n+1 => fun x => Fst r X n x ∨ x = firstOf r (fun z => X z ∧ ¬ Fst r X n z)

theorem listing {r : Int → Int → Prop} {X : Int → Prop}
    (trans : ∀ x y z, r x y → r y z → r x z) (irr : ∀ x, ¬ r x x)
    (total : ∀ x y, X x → X y → x ≠ y → r x y ∨ r y x)
    (bdd : ∀ x, X x → ∃ L : Int, ∀ y, r y x → -L ≤ y ∧ y ≤ L)
    (inf : ∀ L : Int, ∃ x, X x ∧ L < x) :
    ∃ f : Nat → Int, (∀ n, X (f n)) ∧ (∀ i j, i < j → r (f i) (f j)) ∧ (∀ x, X x → ∃ i, f i = x) := by
  let f : Nat → Int := fun n => firstOf r (fun z => X z ∧ ¬ Fst r X n z)
  have Fb : ∀ n, ∃ B : Int, ∀ x, Fst r X n x → x ≤ B := by
    intro n
    induction n with
    | zero => exact ⟨0, fun x h => h.elim⟩
    | succ n ih =>
      obtain ⟨B, hB⟩ := ih
      refine ⟨B.natAbs + (f n).natAbs, ?_⟩
      intro x hx
      rcases hx with h | h
      · have := hB x h; omega
      · have : x = f n := h
        omega
  have spec : ∀ n, (X (f n) ∧ ¬ Fst r X n (f n)) ∧
      ∀ y, (X y ∧ ¬ Fst r X n y) → y ≠ f n → r (f n) y := by
    intro n
    obtain ⟨B, hB⟩ := Fb n
    obtain ⟨x, hx, hxB⟩ := inf B
    have h := exists_first trans irr total bdd (fun z => X z ∧ ¬ Fst r X n z) (fun _ h => h.1) x
      ⟨hx, fun h => by have := hB x h; omega⟩
    have e : f n = Classical.choose h := dif_pos h
    rw [e]
    exact Classical.choose_spec h
  have Fmono : ∀ i j, i ≤ j → ∀ x, Fst r X i x → Fst r X j x := by
    intro i j h
    induction h with
    | refl => exact fun _ h => h
    | step _ ih => exact fun x h => Or.inl (ih x h)
  have Fmem : ∀ n x, Fst r X n x → ∃ i, i < n ∧ f i = x := by
    intro n
    induction n with
    | zero => intro x h; exact h.elim
    | succ n ih =>
      intro x h
      rcases h with h | h
      · obtain ⟨i, a, b⟩ := ih x h; exact ⟨i, by omega, b⟩
      · exact ⟨n, by omega, h.symm⟩
  have mono : ∀ i j, i < j → r (f i) (f j) := by
    intro i j hij
    have hj := (spec j).1
    refine (spec i).2 (f j) ⟨hj.1, fun h => hj.2 (Fmono i j (by omega) _ h)⟩ ?_
    intro e
    exact hj.2 (Fmono (i+1) j hij _ (Or.inr e))
  refine ⟨f, fun n => (spec n).1.1, mono, ?_⟩
  intro x hx
  apply Classical.byContradiction
  intro hno
  have hall : ∀ n, r (f n) x := fun n =>
    (spec n).2 x ⟨hx, fun h => let ⟨i, _, e⟩ := Fmem n x h; hno ⟨i, e⟩⟩ (fun e => hno ⟨n, e.symm⟩)
  obtain ⟨L, hL⟩ := bdd x hx
  -- a uniform index bound for the values in [-L, L]
  have coll : ∀ n : Nat, ∃ J : Nat, ∀ y, -L ≤ y → y < -L + n → (∃ i, f i = y) → ∃ i, i ≤ J ∧ f i = y := by
    intro n
    induction n with
    | zero => exact ⟨0, fun y a b => by omega⟩
    | succ n ih =>
      obtain ⟨J, hJ⟩ := ih
      by_cases h : ∃ i, f i = -L + n
      · obtain ⟨i0, hi0⟩ := h
        refine ⟨J + i0, fun y a b hi => ?_⟩
        by_cases e : y = -L + n
        · exact ⟨i0, by omega, by rw [e]; exact hi0⟩
        · obtain ⟨i, a1, a2⟩ := hJ y a (by omega) hi
          exact ⟨i, by omega, a2⟩
      · refine ⟨J, fun y a b hi => ?_⟩
        by_cases e : y = -L + n
        · subst e; exact absurd hi h
        · exact hJ y a (by omega) hi
  obtain ⟨J, hJ⟩ := coll (2*L+1).toNat
  have hb := hL _ (hall (J+1))
  obtain ⟨i, h1, h2⟩ := hJ (f (J+1)) hb.1 (by omega) ⟨_, rfl⟩
  have := mono i (J+1) (by omega)
  rw [h2] at this
  exact irr _ this

/-! ## 8. The gap theorem -/

structure St (S : Int → Prop) where
  P : Int → Prop
  lt : Int → Int → Prop
  E : Nat → Int → Bool
  M : Int
  K : Int
  inv : Inv S P lt E M K

/-- the one-element start P = (0) -/
def start (S : Int → Prop) : St S where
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

/-- one state extends another -/
def Ext {S} (s t : St S) : Prop :=
  s.M + 1 ≤ t.M ∧ (∀ x, 0 ≤ x → x ≤ s.M+1 → t.P x) ∧ (∀ x, s.P x → t.P x) ∧
    (∀ x y, s.lt x y → t.lt x y) ∧ (∀ x y, t.lt x y → s.P y → s.lt x y)

/-- The order version. -/
theorem gap_order (S : Int → Prop) (G : ∀ N : Int, ∃ K, N ≤ K ∧ GapAt S K) (hA : CondA S) :
    ∃ r : Int → Int → Prop, (∀ x y, r x y → XS S x ∧ XS S y) ∧
      (∀ x y z, r x y → r y z → r x z) ∧ (∀ x, ¬ r x x) ∧
      (∀ x y, XS S x → XS S y → x ≠ y → r x y ∨ r y x) ∧
      (∀ x, XS S x → ∃ L : Int, ∀ y, r y x → -L ≤ y ∧ y ≤ L) ∧
      (∀ a b, r a b → r b (2*b-a) → XS S (3*b-2*a) → r (3*b-2*a) (2*b-a)) := by
  obtain ⟨gap, g1, g2, g3⟩ := exists_gap S G
  have ex : ∀ s : St S, ∃ t : St S, Ext s t := by
    intro s
    obtain ⟨P', lt', E', M', K', h1, h2⟩ := step hA g1 g2 g3 s.inv
    exact ⟨⟨P', lt', E', M', K', h1⟩, h2⟩
  let q : Nat → St S := fun n => Nat.rec (start S) (fun _ s => Classical.choose (ex s)) n
  have hq : ∀ n, Ext (q n) (q (n+1)) := fun n => Classical.choose_spec (ex (q n))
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

/-- f is a listing (bijection from ℕ) of the set X -/
def IsListing (f : Nat → Int) (X : Int → Prop) : Prop :=
  (∀ i j, f i = f j → i = j) ∧ (∀ x, X x ↔ ∃ i, f i = x)

/-- f has a monotone 4AP: positions i1 < i2 < i3 < i4 carrying a, a+d, a+2d, a+3d, d ≠ 0 -/
def HasMono4AP (f : Nat → Int) : Prop :=
  ∃ i1 i2 i3 i4 a d, i1 < i2 ∧ i2 < i3 ∧ i3 < i4 ∧ d ≠ 0 ∧
    f i1 = a ∧ f i2 = a + d ∧ f i3 = a + 2*d ∧ f i4 = a + 3*d

/-- **Gap theorem.**  Let S be a set of integers such that
    (G) S ∩ (K,2K) = ∅ for arbitrarily large K, and
    (A) S contains no s1 < s2 < s3 in arithmetic progression with s2 ≥ 2 s1.
    Then N₀ ∪ (−S) has a listing without a monotone 4-term arithmetic progression. -/
theorem gap_theorem (S : Int → Prop)
    (G : ∀ N : Int, ∃ K, N ≤ K ∧ ∀ s, S s → ¬ (K < s ∧ s < 2*K))
    (A : ∀ s1 s2 s3, S s1 → S s2 → S s3 → s1 < s2 → s1 + s3 = 2*s2 → ¬ 2*s1 ≤ s2) :
    ∃ f : Nat → Int, IsListing f (fun x => 0 ≤ x ∨ S (-x)) ∧ ¬ HasMono4AP f := by
  obtain ⟨r, dom, trans, irr, total, bdd, clos⟩ := gap_order S G A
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

/-! ## 9. Corollaries -/

/-- Session-26 Theorem 1: positive S whose consecutive ratios are at least 2. -/
theorem ratio_two (S : Int → Prop) (hpos : ∀ s, S s → 0 < s)
    (h : ∀ s t, S s → S t → s < t → 2*s ≤ t) :
    ∃ f : Nat → Int, IsListing f (fun x => 0 ≤ x ∨ S (-x)) ∧ ¬ HasMono4AP f := by
  apply gap_theorem S
  · intro N
    by_cases hb : ∃ s, S s ∧ N ≤ s
    · obtain ⟨s, hs, hN⟩ := hb
      exact ⟨s, hN, fun t ht hc => by have := h s t hs ht hc.1; omega⟩
    · exact ⟨N, Int.le_refl _, fun t ht hc => hb ⟨t, ht, by omega⟩⟩
  · intro s1 s2 s3 h1 h2 h3 hl he _
    have := h s2 s3 h2 h3 (by omega)
    have := hpos s1 h1
    omega

/-- integers whose leading ternary digit is 2 -/
def LeadTwo (s : Int) : Prop := ∃ k : Nat, 2 * (3:Int)^k ≤ s ∧ s < (3:Int)^(k+1)

theorem three_pow_pos (k : Nat) : (k:Int) < (3:Int)^k := by
  induction k with
  | zero => decide
  | succ n ih => rw [Int.pow_succ]; omega

theorem three_pow_mono {j k : Nat} (h : j ≤ k) : (3:Int)^j ≤ (3:Int)^k := by
  induction h with
  | refl => exact Int.le_refl _
  | step _ ih => rename_i m _; have := three_pow_pos m; rw [Int.pow_succ]; omega

/-- The positive-lower-density example: N₀ together with all −s, s of leading ternary digit 2. -/
theorem leading_ternary_two :
    ∃ f : Nat → Int, IsListing f (fun x => 0 ≤ x ∨ LeadTwo (-x)) ∧ ¬ HasMono4AP f := by
  apply gap_theorem LeadTwo
  · intro N
    refine ⟨(3:Int)^N.natAbs, by have := three_pow_pos N.natAbs; omega, ?_⟩
    intro s ⟨k, h1, h2⟩ hc
    by_cases hk : N.natAbs ≤ k
    · have := three_pow_mono hk; omega
    · have := three_pow_mono (show k+1 ≤ N.natAbs by omega); omega
  · intro s1 s2 s3 ⟨i, a1, a2⟩ ⟨j, b1, b2⟩ ⟨k, c1, c2⟩ hl he h2
    have p1 := three_pow_pos i
    have p2 := three_pow_pos j
    by_cases hk : k ≤ j
    · have := three_pow_mono (show k+1 ≤ j+1 by omega)
      rw [Int.pow_succ] at this b2
      omega
    · have := three_pow_mono (show j+1 ≤ k by omega)
      rw [Int.pow_succ] at this b2
      omega

/-- S = ∅: the naturals have a listing without a monotone 4AP (Erdős #196, already known). -/
theorem naturals : ∃ f : Nat → Int, IsListing f (fun x => 0 ≤ x) ∧ ¬ HasMono4AP f := by
  obtain ⟨f, h1, h2⟩ := ratio_two (fun _ => False) (fun _ h => h.elim) (fun _ _ h => h.elim)
  exact ⟨f, ⟨h1.1, fun x => by have := h1.2 x; simp only [or_false] at this; exact this⟩, h2⟩

end Gap

#print axioms Gap.gap_theorem
#print axioms Gap.ratio_two
#print axioms Gap.leading_ternary_two
#print axioms Gap.naturals
