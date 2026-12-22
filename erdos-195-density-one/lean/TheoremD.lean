/-
  Erdos #195, session 29, agent merge-6: Lean proof of merge-3's Theorem D.
  Sections 1-3 and 7 (dyadic classes, orders of type omega) come from s28 lean-1 / lean-2.
  Core Lean 4.14.0 only, no Mathlib.  Main statements: theoremD, density_one.
-/
open Classical

namespace NC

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

theorem compat_false : Compat (fun _ _ => False) := by
  intro _ _ _ _ _ _ h; exact h.elim

theorem pow_le_mono {i j : Nat} (h : i ≤ j) : (2:Int)^i ≤ (2:Int)^j := by
  induction h with
  | refl => exact Int.le_refl _
  | @step m _ ih => have := two_pow_pos m; rw [Int.pow_succ]; omega

theorem pow_lt_of {i j : Nat} (h : (2:Int)^i < (2:Int)^j) : i < j := by
  apply Classical.byContradiction
  intro hc
  have := pow_le_mono (show j ≤ i by omega)
  omega

theorem pow_dvd_mono {i j : Nat} (h : i ≤ j) : (2:Int)^i ∣ (2:Int)^j := by
  induction h with
  | refl => exact Int.dvd_refl _
  | step _ ih => rw [Int.pow_succ]; exact Int.dvd_trans ih (Int.dvd_mul_right _ _)

/-! ## 7. Orders of type ω -/

theorem filter_len (l : List Int) (z : Int) (h : z ∈ l) :
    (l.filter (fun x => decide (x ≠ z))).length < l.length := by
  induction l with
  | nil => cases h
  | cons a t ih =>
    by_cases ha : a = z
    · subst ha
      have := List.length_filter_le (fun x => decide (x ≠ a)) t
      simp only [List.filter, List.length_cons]
      simp only [ne_eq, not_true, decide_False] at *
      omega
    · have hz : z ∈ t := by
        cases h with
        | head => exact absurd rfl ha
        | tail _ h => exact h
      have := ih hz
      have e : decide (a ≠ z) = true := by simp [ha]
      simp only [List.filter, e, List.length_cons]
      omega

theorem least_of {L : Int → Int → Prop} (irr : ∀ x, ¬ L x x)
    (trans : ∀ x y z, L x y → L y z → L x z) (p : Int → Prop) :
    ∀ (n : Nat) (l : List Int) (y : Int), l.length ≤ n → p y → (∀ x, L x y → x ∈ l) →
      ∃ m, p m ∧ ∀ z, p z → ¬ L z m := by
  intro n
  induction n with
  | zero =>
    intro l y hl hy hc
    refine ⟨y, hy, fun z _ hz => ?_⟩
    have := List.length_pos_of_mem (hc z hz); omega
  | succ n ih =>
    intro l y hl hy hc
    by_cases h : ∃ z, p z ∧ L z y
    · obtain ⟨z, hz, hzy⟩ := h
      have := filter_len l z (hc z hzy)
      refine ih (l.filter (fun x => decide (x ≠ z))) z (by omega) hz ?_
      intro x hx
      rw [List.mem_filter]
      refine ⟨hc x (trans _ _ _ hx hzy), ?_⟩
      have : x ≠ z := fun e => irr z (e ▸ hx)
      simp [this]
    · exact ⟨y, hy, fun z hz hz' => h ⟨z, hz, hz'⟩⟩

theorem enum {X : Int → Prop} {L : Int → Int → Prop} (dom : ∀ x y, L x y → X x ∧ X y)
    (irr : ∀ x, ¬ L x x) (trans : ∀ x y z, L x y → L y z → L x z)
    (total : ∀ x y, X x → X y → x ≠ y → L x y ∨ L y x)
    (fin : ∀ y, X y → ∃ l : List Int, ∀ x, L x y → x ∈ l)
    (ne : ∃ x, X x) (nomax : ∀ x, X x → ∃ y, L x y) :
    ∃ f : Nat → Int, (∀ n, X (f n)) ∧ (∀ x, X x → ∃ n, f n = x) ∧
      (∀ i j, i < j → L (f i) (f j)) := by
  obtain ⟨x0, hx0⟩ := ne
  obtain ⟨m0, hm0, hm0'⟩ : ∃ m, X m ∧ ∀ z, X z → ¬ L z m := by
    obtain ⟨l, hl⟩ := fin x0 hx0
    exact least_of irr trans X _ l x0 (Nat.le_refl _) hx0 hl
  have hs : ∀ x : {x // X x}, ∃ y : {x // X x}, L x.1 y.1 ∧ ∀ z, L x.1 z → ¬ L z y.1 := by
    intro x
    obtain ⟨y, hy⟩ := nomax x.1 x.2
    obtain ⟨l, hl⟩ := fin y (dom _ _ hy).2
    obtain ⟨m, h1, h2⟩ := least_of irr trans (fun z => L x.1 z) _ l y (Nat.le_refl _) hy hl
    exact ⟨⟨m, (dom _ _ h1).2⟩, h1, h2⟩
  let g : Nat → {x // X x} := fun n => Nat.rec ⟨m0, hm0⟩ (fun _ x => Classical.choose (hs x)) n
  have g0 : (g 0).1 = m0 := rfl
  have gs : ∀ n, L (g n).1 (g (n+1)).1 ∧ ∀ z, L (g n).1 z → ¬ L z (g (n+1)).1 :=
    fun n => Classical.choose_spec (hs (g n))
  have mono : ∀ i j, i < j → L (g i).1 (g j).1 := by
    intro i j h
    induction h with
    | refl => exact (gs i).1
    | step _ ih => exact trans _ _ _ ih (gs _).1
  have len : ∀ (n : Nat) (l : List Int), (∀ x, L x (g n).1 → x ∈ l) → n ≤ l.length := by
    intro n
    induction n with
    | zero => intros; exact Nat.zero_le _
    | succ n ih =>
      intro l hl
      have h1 := filter_len l (g n).1 (hl _ (gs n).1)
      have := ih (l.filter (fun x => decide (x ≠ (g n).1))) (by
        intro x hx
        rw [List.mem_filter]
        refine ⟨hl x (trans _ _ _ hx (gs n).1), ?_⟩
        have : x ≠ (g n).1 := fun e => irr _ (e ▸ hx)
        simp [this])
      omega
  refine ⟨fun n => (g n).1, fun n => (g n).2, ?_, mono⟩
  intro x hx
  apply Classical.byContradiction
  intro hn
  have hn' : ∀ n, (g n).1 ≠ x := fun n e => hn ⟨n, e⟩
  have below : ∀ n, L (g n).1 x := by
    intro n
    induction n with
    | zero =>
      rcases total _ _ (g 0).2 hx (hn' 0) with h | h
      · exact h
      · rw [g0] at h; exact absurd h (hm0' x hx)
    | succ n ih =>
      rcases total _ _ (g (n+1)).2 hx (hn' (n+1)) with h | h
      · exact h
      · exact absurd h ((gs n).2 x ih)
  obtain ⟨l, hl⟩ := fin x hx
  have := len (l.length+1) l (fun y hy => hl y (trans _ _ _ hy (below (l.length+1))))
  omega

/-- a list containing every integer of [-n, n] -/
def box : Nat → List Int
  | 0 => [0]
  | n+1 => ((n:Int)+1) :: (-((n:Int)+1)) :: box n

theorem mem_box : ∀ (n : Nat) (x : Int), x.natAbs ≤ n → x ∈ box n := by
  intro n
  induction n with
  | zero => intro x h; have : x = 0 := by omega
            subst this; simp [box]
  | succ n ih =>
    intro x h
    by_cases h' : x.natAbs ≤ n
    · simp [box, ih x h']
    · rcases (show x = (n:Int)+1 ∨ x = -((n:Int)+1) by omega) with e | e
      · rw [e]; simp [box]
      · rw [e]; simp [box]

/-- `f` lists the set X in type ω, each element once -/
def Lists (f : Nat → Int) (X : Int → Prop) : Prop :=
  (∀ i j, f i = f j → i = j) ∧ (∀ x, X x ↔ ∃ n, f n = x)

/-- `f` has no monotone 4-term AP (increasing or decreasing) -/
def No4AP (f : Nat → Int) : Prop :=
  ∀ (a d : Int) (i j k l : Nat), d ≠ 0 → i < j → j < k → k < l →
    ¬ (f i = a ∧ f j = a + d ∧ f k = a + 2*d ∧ f l = a + 3*d)

theorem cls_cls (k : Nat) (x : Int) : cls k (cls k x) = cls k x := by
  simp [cls, Int.emod_emod]


/-- sign; 0 counts as nonnegative -/
def sg (x : Int) : Bool := decide (0 ≤ x)
theorem sg_t {x : Int} : sg x = true ↔ 0 ≤ x := by simp [sg]
theorem sg_f {x : Int} : sg x = false ↔ x < 0 := by simp [sg]; omega

def extN (P Q : Int → Prop) (lt lB : Int → Int → Prop) (x y : Int) : Prop :=
  (P x ∧ P y ∧ lt x y) ∨ (P x ∧ ¬ P y ∧ Q y) ∨ (¬ P x ∧ ¬ P y ∧ Q x ∧ Q y ∧ lB x y)

/-- V is infinite (otherwise it has no listing indexed by ℕ) -/
def Infinite (V : Int → Prop) : Prop := ∀ N : Nat, ∃ x, V x ∧ N < x.natAbs



/-! ## Theorem D (merge-3), formalised by merge-6: windows, turn-taking, permanent preferences -/

theorem npow_mono {a b : Nat} (h : a ≤ b) : 2^a ≤ 2^b := Nat.pow_le_pow_right (by decide) h
theorem lt2 (n : Nat) : n < 2^n := by
  induction n with
  | zero => decide
  | succ n ih => rw [Nat.pow_succ]; omega
theorem cast2 (n : Nat) : ((2^n : Nat) : Int) = (2:Int)^n := by
  induction n with
  | zero => rfl
  | succ n ih => rw [Nat.pow_succ, Int.pow_succ, ← ih]; simp

theorem far {k : Nat} {x y : Int} (h : cls k x = cls k y) (hne : x ≠ y) : 2^k ≤ (x-y).natAbs := by
  have hm := two_pow_pos k
  have hc := cast2 k
  unfold cls at h
  have d1 := Int.emod_add_ediv x ((2:Int)^k)
  have d2 := Int.emod_add_ediv y ((2:Int)^k)
  have e : x - y = (2:Int)^k * (x / (2:Int)^k - y / (2:Int)^k) := by rw [Int.mul_sub]; omega
  have hz : x / (2:Int)^k - y / (2:Int)^k ≠ 0 := by
    intro h0; rw [h0] at e; simp at e; omega
  rw [e, Int.natAbs_mul]
  have a : ((2:Int)^k).natAbs = 2^k := by omega
  rw [a]
  exact Nat.le_mul_of_pos_right _ (by omega)

/-- elements of size ≤ U are separated at level l if 2U < 2^l -/
theorem sepU {l k U : Nat} {x y : Int} (hl : 2*U < 2^l) (hk : l ≤ k) (hx : x.natAbs ≤ U) (hy : y.natAbs ≤ U)
    (h : cls k x = cls k y) : x = y := by
  apply Classical.byContradiction; intro hne
  have := far h hne
  have := npow_mono hk
  omega

theorem bx {x y q : Bool} (h : y = !x) (h1 : x ≠ q) : y = q := by
  revert h h1; cases x <;> cases y <;> cases q <;> simp
theorem bx' {x y q : Bool} (h : y = !x) (h1 : x = q) : y ≠ q := by
  revert h h1; cases x <;> cases y <;> cases q <;> simp

/-! ### orders: tree order with one extra "group" digit at level n0 -/

noncomputable def dg (n0 : Nat) (g : Int → Nat) (e : Nat → Nat → Int → Bool) (k : Nat) (x : Int) : Nat :=
  (if k < n0 then 0 else 2 * g x) + (if bit k x = e (g x) k (cls k x) then 0 else 1)

section order
variable {n0 : Nat} {g : Int → Nat} {e : Nat → Nat → Int → Bool} (he : ∀ i j k r, k < n0 → e i k r = e j k r)
include he

theorem dg_eq {k x y} (h : cls (k+1) x = cls (k+1) y) (hg : k < n0 ∨ g x = g y) : dg n0 g e k x = dg n0 g e k y := by
  have := (cls_succ _ _ _).1 h
  unfold dg
  rw [this.1, this.2]
  rcases hg with hg | hg
  · rw [he (g x) (g y) k _ hg]; simp [hg]
  · rw [hg]

/-- split below n0, or equal groups: tree order -/
theorem ord_tree {k x y} (hs : split k x y) (hg : k < n0 ∨ g x = g y) :
    lex (dg n0 g e) x y ↔ bit k x = e (g x) k (cls k x) := by
  have below : ∀ j, j < k → dg n0 g e j x = dg n0 g e j y := fun j hj =>
    dg_eq he (cls_mono (show j+1 ≤ k by omega) hs.1) (hg.imp (fun h => by omega) id)
  have a : dg n0 g e k x < dg n0 g e k y ↔ bit k x = e (g x) k (cls k x) := by
    have e1 : e (g y) k (cls k y) = e (g x) k (cls k x) := by
      rw [← hs.1]
      rcases hg with h | h
      · exact he _ _ _ _ h
      · rw [h]
    have e2 : (if k < n0 then 0 else 2 * g x) = (if k < n0 then 0 else 2 * g y) := by
      rcases hg with h | h
      · simp [h]
      · rw [h]
    unfold dg
    rw [e1, e2, hs.2]
    cases bit k x <;> cases e (g x) k (cls k x) <;> simp
  have a' : dg n0 g e k x ≠ dg n0 g e k y := by
    have e1 : e (g y) k (cls k y) = e (g x) k (cls k x) := by
      rw [← hs.1]
      rcases hg with h | h
      · exact he _ _ _ _ h
      · rw [h]
    have e2 : (if k < n0 then 0 else 2 * g x) = (if k < n0 then 0 else 2 * g y) := by
      rcases hg with h | h
      · simp [h]
      · rw [h]
    unfold dg
    rw [e1, e2, hs.2]
    cases bit k x <;> cases e (g x) k (cls k x) <;> simp
  rw [← a]
  constructor
  · intro ⟨m, h1, h2⟩
    rcases Nat.lt_trichotomy m k with h | h | h
    · rw [below m h] at h2; omega
    · subst h; exact h2
    · exact absurd (h1 k h) a'
  · intro h; exact ⟨k, below, h⟩

/-- split at or above n0, different groups: the smaller group first -/
theorem ord_grp {k x y} (hs : split k x y) (hk : n0 ≤ k) (hg : g x ≠ g y) :
    lex (dg n0 g e) x y ↔ g x < g y := by
  have below : ∀ j, j < n0 → dg n0 g e j x = dg n0 g e j y := fun j hj =>
    dg_eq he (cls_mono (show j+1 ≤ k by omega) hs.1) (Or.inl hj)
  have key : ∀ u v, g u < g v → dg n0 g e n0 u < dg n0 g e n0 v := by
    intro u v h
    unfold dg
    simp only [Nat.lt_irrefl, if_false]
    have : (if bit n0 u = e (g u) n0 (cls n0 u) then 0 else 1) ≤ 1 := by
      by_cases h : bit n0 u = e (g u) n0 (cls n0 u) <;> simp [h]
    omega
  constructor
  · intro ⟨m, h1, h2⟩
    apply Classical.byContradiction; intro hn
    have hk' := key y x (by omega)
    rcases Nat.lt_trichotomy m n0 with h | h | h
    · rw [below m h] at h2; omega
    · subst h; omega
    · have := h1 n0 h; omega
  · intro h; exact ⟨n0, below, key x y h⟩

theorem ord_total {x y : Int} (h : x ≠ y) : lex (dg n0 g e) x y ∨ lex (dg n0 g e) y x := by
  obtain ⟨k, hs⟩ := split_ne h
  by_cases hg : k < n0 ∨ g x = g y
  · by_cases hb : bit k x = e (g x) k (cls k x)
    · exact Or.inl ((ord_tree he hs hg).2 hb)
    · refine Or.inr ((ord_tree he (split_symm hs) (hg.imp id Eq.symm)).2 ?_)
      have : e (g y) k (cls k y) = e (g x) k (cls k x) := by
        rw [← hs.1]
        rcases hg with h | h
        · exact he _ _ _ _ h
        · rw [h]
      rw [this]; exact bx hs.2 hb
  · have h1 : n0 ≤ k := by
      apply Classical.byContradiction; intro h; exact hg (Or.inl (by omega))
    have h2 : g x ≠ g y := fun h => hg (Or.inr h)
    rcases Nat.lt_or_ge (g x) (g y) with h | h
    · exact Or.inl ((ord_grp he hs h1 h2).2 h)
    · exact Or.inr ((ord_grp he (split_symm hs) h1 (Ne.symm h2)).2 (by omega))
end order

/-! ### ranks -/

/-- the first n preference digits (1 = preferred child) read as a number -/
noncomputable def rk (q : Nat → Int → Bool) : Nat → Int → Nat
  | 0, _ => 0
  | j+1, x => 2 * rk q j x + (if bit j x = q j (cls j x) then 1 else 0)

theorem rk_congr (q) : ∀ n x y, cls n x = cls n y → rk q n x = rk q n y := by
  intro n
  induction n with
  | zero => intros; rfl
  | succ n ih =>
    intro x y h
    have := (cls_succ _ _ _).1 h
    simp only [rk]; rw [ih x y this.1, this.1, this.2]

theorem rk_lt (q) : ∀ n x, rk q n x < 2^n := by
  intro n
  induction n with
  | zero => intro x; exact Nat.lt_succ_self 0
  | succ n ih =>
    intro x
    have := ih x
    have : (if bit n x = q n (cls n x) then 1 else 0) ≤ 1 := by
      by_cases h : bit n x = q n (cls n x) <;> simp [h]
    simp only [rk]; rw [Nat.pow_succ]; omega

theorem rk_mono (q) {k : Nat} {x y : Int} (hc : cls k x = cls k y) (hy : bit k y ≠ q k (cls k y))
    (hx : bit k x = q k (cls k y)) : ∀ n, k < n → rk q n y < rk q n x := by
  intro n hn
  induction hn with
  | refl =>
    simp only [rk]
    rw [rk_congr q k x y hc, hc, if_neg hy, if_pos hx]; omega
  | @step n _ ih =>
    have : (if bit n y = q n (cls n y) then 1 else 0) ≤ 1 := by
      by_cases h : bit n y = q n (cls n y) <;> simp [h]
    simp only [rk]; omega

/-! ### hypothesis (H) and the invariants -/

/-- (H): for every N there is a level n ≥ N and window positions κ i r (i < 2^n the rank, r the class mod 2^n),
    all ≥ N and growing by a factor 3 with i, such that V has no x < 0, x ≡ r mod 2^n, with κ < |x| ≤ 4κ. -/
def HypH (V : Int → Prop) : Prop := ∀ N : Nat, ∃ n, N ≤ n ∧ ∃ κ : Nat → Int → Nat,
  (∀ i r, i < 2^n → N ≤ κ i r) ∧ (∀ i i' r r', i < i' → i' < 2^n → 3 * κ i r ≤ κ i' r') ∧
  (∀ i x, i < 2^n → V x → sg x = false → κ i (cls n x) < x.natAbs → 4 * κ i (cls n x) < x.natAbs)

/-- preference of sign t: E for +, the opposite for − -/
def pf (E : Nat → Int → Bool) (t : Bool) (k : Nat) (r : Int) : Bool := if t then E k r else !E k r

structure Core (V P : Int → Prop) (lt : Int → Int → Prop) (E : Nat → Int → Bool) (l U : Nat) : Prop where
  dom : ∀ x y, lt x y → P x ∧ P y
  irr : ∀ x, ¬ lt x x
  trans : ∀ x y z, lt x y → lt y z → lt x z
  total : ∀ x y, P x → P y → x ≠ y → lt x y ∨ lt y x
  sub : ∀ x, P x → V x
  bd : ∀ x, P x → x.natAbs ≤ U
  sep : 2*U < 2^l
  I1 : ∀ a b, lt a b → lt b (2*b-a) → V (3*b-2*a) → lt (3*b-2*a) (2*b-a)
  F : ∀ k a b, P a → V b → sg b = sg a → cls k b = cls k a → 2 * b.natAbs ≤ a.natAbs →
    (k < l → bit k a ≠ pf E (sg a) k (cls k a) ∧ bit k b = pf E (sg a) k (cls k a)) → P b

/-- before a + stage -/
structure InvA (V P : Int → Prop) (lt : Int → Int → Prop) (E : Nat → Int → Bool) (l U : Nat) : Prop where
  c : Core V P lt E l U
  I2 : ∀ a b k, lt a b → split k a b → V (2*b-a) → V (3*b-2*a) → ¬ P (2*b-a) → ¬ P (3*b-2*a) →
    sg (2*b-a) = sg (3*b-2*a) → bit k b = pf E (sg (2*b-a)) k (cls k a)
  I3 : ∀ a x, P a → sg a = true → V x → sg x = false → x.natAbs ≤ a.natAbs → P x

/-- before a − stage; the classes mod 2^n0 carry the cuts KC -/
structure InvB (V P : Int → Prop) (lt : Int → Int → Prop) (E : Nat → Int → Bool) (l U n0 : Nat) (KC : Int → Nat) : Prop where
  c : Core V P lt E l U
  nl : n0 ≤ l
  KCc : ∀ x y, cls n0 x = cls n0 y → KC x = KC y
  KU : ∀ x, KC x ≤ U
  pos : ∀ x, V x → sg x = true → x.natAbs ≤ KC x → P x
  inK : ∀ x, P x → x.natAbs ≤ KC x
  win : ∀ x, V x → sg x = false → KC x < x.natAbs → 4 * KC x < x.natAbs
  I2 : ∀ a b k, k < n0 → lt a b → split k a b → V (2*b-a) → V (3*b-2*a) → ¬ P (2*b-a) → ¬ P (3*b-2*a) →
    sg (2*b-a) = sg (3*b-2*a) → bit k b = pf E (sg (2*b-a)) k (cls k a)
  I2' : ∀ a b k, n0 ≤ k → lt a b → split k a b → bit k b = E k (cls k a)
  I3 : ∀ a x, P a → sg a = false → V x → sg x = true → x.natAbs ≤ a.natAbs → P x

/-! ### extension of the order by a block -/

section ext
variable {P Q : Int → Prop} {lt lB : Int → Int → Prop} (dom : ∀ x y, lt x y → P x ∧ P y)
  (irr : ∀ x, ¬ lt x x) (trans : ∀ x y z, lt x y → lt y z → lt x z)
  (total : ∀ x y, P x → P y → x ≠ y → lt x y ∨ lt y x) (PQ : ∀ x, P x → Q x)
  (birr : ∀ x, ¬ lB x x) (btrans : ∀ x y z, lB x y → lB y z → lB x z)
  (btotal : ∀ x y, x ≠ y → lB x y ∨ lB y x)

theorem ext_toP {x y} (h : extN P Q lt lB x y) (hy : P y) : P x ∧ lt x y := by
  rcases h with h | h | h
  · exact ⟨h.1, h.2.2⟩
  · exact absurd hy h.2.1
  · exact absurd hy h.2.1
theorem ext_toB {x y} (h : extN P Q lt lB x y) (hx : ¬ P x) : ¬ P y ∧ lB x y := by
  rcases h with h | h | h
  · exact absurd h.1 hx
  · exact absurd h.1 hx
  · exact ⟨h.2.1, h.2.2.2.2⟩
include PQ in
theorem ext_dom {x y} (h : extN P Q lt lB x y) : Q x ∧ Q y := by
  rcases h with h | h | h
  · exact ⟨PQ _ h.1, PQ _ h.2.1⟩
  · exact ⟨PQ _ h.1, h.2.2⟩
  · exact ⟨h.2.2.1, h.2.2.2.1⟩
include irr birr in
theorem ext_irr (x) : ¬ extN P Q lt lB x x := by
  intro h
  by_cases hx : P x
  · exact irr x (ext_toP h hx).2
  · exact birr x (ext_toB h hx).2
include PQ trans btrans in
theorem ext_trans (x y z) (h1 : extN P Q lt lB x y) (h2 : extN P Q lt lB y z) : extN P Q lt lB x z := by
  have qx := (ext_dom PQ h1).1
  have qz := (ext_dom PQ h2).2
  by_cases hz : P z
  · have a := ext_toP h2 hz
    have b := ext_toP h1 a.1
    exact Or.inl ⟨b.1, hz, trans _ _ _ b.2 a.2⟩
  · by_cases hx : P x
    · exact Or.inr (Or.inl ⟨hx, hz, qz⟩)
    · have a := ext_toB h1 hx
      have b := ext_toB h2 a.1
      exact Or.inr (Or.inr ⟨hx, hz, qx, qz, btrans _ _ _ a.2 b.2⟩)
include total btotal in
theorem ext_total (x y) (qx : Q x) (qy : Q y) (hne : x ≠ y) : extN P Q lt lB x y ∨ extN P Q lt lB y x := by
  by_cases hx : P x
  · by_cases hy : P y
    · rcases total x y hx hy hne with h | h
      · exact Or.inl (Or.inl ⟨hx, hy, h⟩)
      · exact Or.inr (Or.inl ⟨hy, hx, h⟩)
    · exact Or.inl (Or.inr (Or.inl ⟨hx, hy, qy⟩))
  · by_cases hy : P y
    · exact Or.inr (Or.inr (Or.inl ⟨hy, hx, qx⟩))
    · rcases btotal x y hne with h | h
      · exact Or.inl (Or.inr (Or.inr ⟨hx, hy, qx, qy, h⟩))
      · exact Or.inr (Or.inr (Or.inr ⟨hy, hx, qy, qx, h⟩))
end ext

theorem fin_max (f : Int → Nat) (n : Nat) : ∃ B, ∀ x, f (cls n x) ≤ B := by
  have : ∀ l : List Int, ∃ B, ∀ x, x ∈ l → f x ≤ B := by
    intro l
    induction l with
    | nil => exact ⟨0, fun x h => by cases h⟩
    | cons z l ih =>
      obtain ⟨B, ih⟩ := ih
      refine ⟨B + f z, fun x hx => ?_⟩
      cases hx with
      | head => omega
      | tail _ hx => have := ih x hx; omega
  obtain ⟨B, h⟩ := this (box (2^n))
  refine ⟨B, fun x => h _ (mem_box _ _ ?_)⟩
  have hm := two_pow_pos n
  have hc := cast2 n
  have a : 0 ≤ cls n x := Int.emod_nonneg x (by omega)
  have b : cls n x < (2:Int)^n := Int.emod_lt_of_pos x hm
  omega

/-- the cuts Kf of a stage of sign t, and saturation (S) -/
theorem cuts {V} (H : HypH V) (E : Nat → Int → Bool) (t : Bool) (N : Nat) :
    ∃ (n : Nat) (Kf : Int → Nat) (B : Nat), N ≤ n ∧ (∀ x, N ≤ Kf x) ∧ (∀ x, Kf x ≤ B) ∧
      (∀ x y, cls n x = cls n y → Kf x = Kf y) ∧
      (∀ x, V x → sg x = false → Kf x < x.natAbs → 4 * Kf x < x.natAbs) ∧
      (∀ k x y, k < n → cls k x = cls k y → bit k y ≠ pf E t k (cls k y) → bit k x = pf E t k (cls k y) →
        y.natAbs ≤ Kf y → x.natAbs ≤ 2 * y.natAbs + N → x.natAbs ≤ Kf x) := by
  obtain ⟨n, hn, κ, h1, h2, h3⟩ := H N
  let Kf : Int → Nat := fun x => κ (rk (pf E t) n x) (cls n x)
  have hK : ∀ x y, cls n x = cls n y → Kf x = Kf y := by
    intro x y h; simp only [Kf]; rw [rk_congr _ n x y h, h]
  obtain ⟨B, hB⟩ := fin_max Kf n
  refine ⟨n, Kf, B, hn, fun x => h1 _ _ (rk_lt _ _ _), fun x => ?_, hK, fun x vx sx h => h3 _ x (rk_lt _ _ _) vx sx h, ?_⟩
  · rw [← hK (cls n x) x (cls_cls n x)]; exact hB x
  · intro k x y hk hc hy hx hy' hle
    have a := rk_mono (pf E t) hc hy hx n hk
    have b := h2 _ _ (cls n y) (cls n x) a (rk_lt _ _ _)
    have c : N ≤ Kf y := h1 _ _ (rk_lt _ _ _)
    show x.natAbs ≤ κ (rk (pf E t) n x) (cls n x)
    have : 3 * Kf y ≤ κ (rk (pf E t) n x) (cls n x) := b
    omega

/-- bit of the element of R in the node (k,r), if there is one -/
noncomputable def pick (R : Int → Prop) (k : Nat) (r : Int) : Bool :=
  decide (∃ z, R z ∧ cls k z = r ∧ bit k z = true)
theorem pick_eq {R : Int → Prop} {k z} (hz : R z) (uniq : ∀ y, R y → cls k y = cls k z → y = z) :
    pick R k (cls k z) = bit k z := by
  unfold pick
  cases h : bit k z with
  | true => exact decide_eq_true ⟨z, hz, rfl, h⟩
  | false =>
    refine decide_eq_false (fun ⟨y, h1, h2, h3⟩ => ?_)
    rw [uniq y h1 h2, h] at h3; exact absurd h3 (by decide)

/-- **+ stage** -/
theorem stageA {V P lt E l U} (H : HypH V) (I : InvA V P lt E l U) :
    ∃ P' lt' E' l' U' n0 KC, InvB V P' lt' E' l' U' n0 KC ∧ U + 1 ≤ U' ∧
      (∀ x, V x → sg x = true → x.natAbs ≤ U+1 → P' x) ∧
      (∀ x, P x → P' x) ∧ (∀ x y, lt x y → lt' x y) ∧ (∀ x y, lt' x y → P y → lt x y) := by
  obtain ⟨n, Kf, B, hn, k1, k2, k3, k4, k5⟩ := cuts H E true (U+1+l)
  have C := I.c
  let A : Int → Prop := fun x => V x ∧ sg x = true ∧ x.natAbs ≤ Kf x
  let Q : Int → Prop := fun x => P x ∨ A x
  let e : Nat → Nat → Int → Bool := fun _ k r => if k < n then E k r else pick P k r
  have he : ∀ i j k r, k < 0 → e i k r = e j k r := fun _ _ _ _ _ => rfl
  let lB := lex (dg 0 (fun _ => 0) e)
  let lt' := extN P Q lt lB
  let U' := U + 1 + B
  let l' := n + (2*U' + 1)
  let E' : Nat → Int → Bool := fun k r => if k < n then E k r else !pick P k r
  have PQ : ∀ x, P x → Q x := fun x h => Or.inl h
  have QA : ∀ x, Q x → ¬ P x → A x := fun x h h' => h.resolve_left h'
  have tr : ∀ {k x y}, split k x y → (lB x y ↔ bit k x = e 0 k (cls k x)) := fun hs => ord_tree he hs (Or.inr rfl)
  have dom' : ∀ x y, lt' x y → Q x ∧ Q y := fun x y h => ext_dom PQ h
  have mkB : ∀ x y, Q x → Q y → ¬ P y → (¬ P x → lB x y) → lt' x y := by
    intro x y qx qy hy h
    by_cases hx : P x
    · exact Or.inr (Or.inl ⟨hx, hy, qy⟩)
    · exact Or.inr (Or.inr ⟨hx, hy, qx, qy, h hx⟩)
  have eL : ∀ {k r}, k < n → e 0 k r = E k r := fun h => if_pos h
  have eH : ∀ {k r}, n ≤ k → e 0 k r = pick P k r := fun h => if_neg (by omega)
  have eL' : ∀ {k r}, k < n → E' k r = E k r := fun h => if_pos h
  have eH' : ∀ {k r}, n ≤ k → E' k r = !pick P k r := fun h => if_neg (by omega)
  have pk : ∀ {k z}, n ≤ k → P z → pick P k (cls k z) = bit k z := fun hk hz =>
    pick_eq hz (fun y hy hc => sepU C.sep (by omega) (C.bd _ hy) (C.bd _ hz) hc)
  have Psplit : ∀ {k x y}, split k x y → P x → P y → k < l := by
    intro k x y hs hx hy
    apply Classical.byContradiction; intro h
    have := sepU C.sep (by omega) (C.bd _ hx) (C.bd _ hy) hs.1
    subst this; have := hs.2; revert this; cases bit k x <;> simp
  have S : ∀ k y x, k < n → A y → V x → sg x = true → cls k x = cls k y → bit k y ≠ E k (cls k y) →
      bit k x = E k (cls k y) → x.natAbs ≤ 2 * y.natAbs + U → A x := by
    intro k y x hk ay vx sx hc h1 h2 h3
    exact ⟨vx, sx, k5 k x y hk hc h1 h2 ay.2.2 (by omega)⟩
  -- two elements in list order inside a new ball
  have inB : ∀ a b k, n ≤ k → lt' a b → split k a b → ¬ P b ∧ bit k a = pick P k (cls k a) := by
    intro a b k hk hab hs
    have hb : ¬ P b := by
      intro hb
      have := ext_toP hab hb
      have := Psplit hs this.1 hb
      omega
    refine ⟨hb, ?_⟩
    by_cases ha : P a
    · exact (pk hk ha).symm
    · have := (tr hs).1 (ext_toB hab ha).2
      rw [eH hk] at this; exact this
  have I1' : ∀ a b, lt' a b → lt' b (2*b-a) → V (3*b-2*a) → lt' (3*b-2*a) (2*b-a) := by
    intro a b hab hbc hd
    have hne : a ≠ b := by intro h; subst h; exact ext_irr C.irr (lex_irr _) _ hab
    obtain ⟨k, h1, h2, h3⟩ := ap_split hne
    have qb := (dom' _ _ hab).2
    have qc := (dom' _ _ hbc).2
    by_cases hcP : P (2*b-a)
    · have x1 := ext_toP hbc hcP
      have x2 := ext_toP hab x1.1
      have h := C.I1 a b x2.2 x1.2 hd
      exact Or.inl ⟨(C.dom _ _ h).1, hcP, h⟩
    have hcA := QA _ qc hcP
    by_cases hk : n ≤ k
    · exfalso
      have a1 := (inB _ _ _ hk hab h1).2
      have a2 := (inB _ _ _ hk hbc h2).2
      rw [← h1.1] at a2
      exact bx' h1.2 a1 a2
    have hk : k < n := by omega
    by_cases hdP : P (3*b-2*a)
    · exact Or.inr (Or.inl ⟨hdP, hcP, qc⟩)
    cases hds : sg (3*b-2*a) with
    | false =>
      have hcs := hcA.2.1
      by_cases haP : P a
      · exfalso; apply hdP
        refine I.I3 a _ haP ?_ hd hds ?_ <;> rw [sg_t] at * <;> rw [sg_f] at hds <;> omega
      · exfalso
        have a1 := ext_toB hab haP
        have a2 := ext_toB hbc a1.1
        have b1 := (tr h1).1 a1.2
        have b2 := (tr h2).1 a2.2
        rw [← h1.1] at b2
        exact bx' h1.2 b1 b2
    | true =>
      have hpb : bit k b = E k (cls k b) ∧ (3*b-2*a).natAbs ≤ 2 * (2*b-a).natAbs + U := by
        by_cases hbP : P b
        · have x1 := ext_toP hab hbP
          have := I.I2 a b k x1.2 h1 (hcA.1) hd hcP hdP (hcA.2.1.trans hds.symm)
          rw [hcA.2.1, h1.1] at this
          have := C.bd b hbP
          exact ⟨by assumption, by omega⟩
        · have := (tr h2).1 (ext_toB hbc hbP).2
          rw [eL hk] at this
          have x := (QA b qb hbP).2.1
          have y := hcA.2.1
          rw [sg_t] at x y hds
          exact ⟨this, by omega⟩
      have hnc : bit k (2*b-a) ≠ E k (cls k (2*b-a)) := by rw [← h2.1]; exact bx' h2.2 hpb.1
      have hdb : bit k (3*b-2*a) = E k (cls k (2*b-a)) := bx h3.2 hnc
      have hdA := S k _ _ hk hcA hd hds h3.1.symm hnc hdb hpb.2
      refine mkB _ _ (Or.inr hdA) qc hcP (fun _ => (tr (split_symm h3)).2 ?_)
      rw [eL hk, ← h3.1]; exact hdb
  have F' : ∀ k a b, Q a → V b → sg b = sg a → cls k b = cls k a → 2 * b.natAbs ≤ a.natAbs →
      (k < l' → bit k a ≠ pf E' (sg a) k (cls k a) ∧ bit k b = pf E' (sg a) k (cls k a)) → Q b := by
    intro k a b qa vb hs hc hle hp
    by_cases haP : P a
    · refine Or.inl (C.F k a b haP vb hs hc hle (fun hk => ?_))
      have := hp (by omega)
      have e1 : pf E' (sg a) k (cls k a) = pf E (sg a) k (cls k a) := by unfold pf; rw [eL' (by omega)]
      rw [e1] at this; exact this
    · have aA := QA a qa haP
      by_cases hk : k < n
      · have := hp (by omega)
        have e1 : pf E' (sg a) k (cls k a) = E k (cls k a) := by unfold pf; rw [aA.2.1, eL' hk]; rfl
        rw [e1] at this
        exact Or.inr (S k a b hk aA vb (hs.trans aA.2.1) hc this.1 this.2 (by omega))
      · have := k3 b a (cls_mono (by omega) hc)
        have := aA.2.2
        exact Or.inr ⟨vb, hs.trans aA.2.1, by omega⟩
  have bd' : ∀ x, Q x → x.natAbs ≤ U' := by
    intro x hx
    rcases hx with h | h
    · have := C.bd x h; omega
    · have := k2 x; have := h.2.2; omega
  have sep' : 2*U' < 2^l' := by
    have := lt2 (2*U'+1)
    have := npow_mono (show 2*U'+1 ≤ l' by omega)
    omega
  have QV : ∀ x, Q x → V x := fun x h => h.elim (C.sub x) (fun h => h.1)
  refine ⟨Q, lt', E', l', U', n, Kf, ⟨⟨dom', ext_irr C.irr (lex_irr _), ext_trans C.trans PQ (fun x y z h h' => lex_trans _ h h'),
    ext_total C.total (fun x y h => ord_total he h), QV, bd', sep', I1', F'⟩, by omega, k3, fun x => by have := k2 x; omega,
    fun x vx sx h => Or.inr ⟨vx, sx, h⟩, ?_, k4, ?_, ?_, ?_⟩, by omega, fun x vx sx h => Or.inr ⟨vx, sx, by have := k1 x; omega⟩,
    PQ, ?_, fun x y h hy => (ext_toP h hy).2⟩
  · intro x hx
    rcases hx with h | h
    · have := C.bd x h; have := k1 x; omega
    · exact h.2.2
  · -- I2 below n
    intro a b k hk hab h1 hc hd hcQ hdQ hcd
    obtain ⟨h2, h3⟩ := split_ap h1
    have qa := (dom' _ _ hab).1
    have qb := (dom' _ _ hab).2
    have ee : pf E' (sg (2*b-a)) k (cls k a) = pf E (sg (2*b-a)) k (cls k a) := by unfold pf; rw [eL' hk]
    rw [ee]
    by_cases hbP : P b
    · exact I.I2 a b k (ext_toP hab hbP).2 h1 hc hd (fun h => hcQ (PQ _ h)) (fun h => hdQ (PQ _ h)) hcd
    have hbA := QA _ qb hbP
    have bs := hbA.2.1
    apply Classical.byContradiction; intro hne
    cases hcs : sg (2*b-a) with
    | true =>
      rw [hcs] at hne
      have hne : bit k b ≠ E k (cls k b) := by rw [← h1.1]; exact hne
      refine hcQ (Or.inr (S k b _ hk hbA hc hcs h2.1.symm hne (bx h2.2 hne) ?_))
      by_cases haP : P a
      · have := C.bd a haP; omega
      · have x := (QA a qa haP).2.1
        rw [sg_t] at x bs hcs; omega
    | false =>
      rw [hcs] at hne
      have hpb : bit k b = E k (cls k a) := by
        revert hne; unfold pf; cases bit k b <;> cases E k (cls k a) <;> simp
      have hna : bit k a ≠ E k (cls k a) := by
        intro h; exact bx' h1.2 h hpb
      have hsz : sg a = true ∧ 2 * b.natAbs ≤ a.natAbs := by
        rw [sg_t] at bs ⊢; rw [sg_f] at hcs; omega
      by_cases haP : P a
      · refine hbP (C.F k a b haP hbA.1 (bs.trans hsz.1.symm) h1.1.symm hsz.2 (fun _ => ?_))
        rw [hsz.1]; exact ⟨hna, hpb⟩
      · have := (tr h1).1 (ext_toB hab haP).2
        rw [eL hk] at this; exact hna this
  · -- I2'
    intro a b k hk hab h1
    have := (inB _ _ _ hk hab h1).2
    rw [eH' hk, ← this]; exact h1.2
  · -- I3
    intro a x qa sa vx sx h
    have haP : P a := by
      apply Classical.byContradiction; intro hn
      have := (QA a qa hn).2.1; rw [sa] at this; exact absurd this (by decide)
    have := C.bd a haP
    exact Or.inr ⟨vx, sx, by have := k1 x; omega⟩
  · intro x y h; have := C.dom _ _ h; exact Or.inl ⟨this.1, this.2, h⟩



/-- **− stage** -/
theorem stageB {V P lt E l U n0 KC} (H : HypH V) (I : InvB V P lt E l U n0 KC) :
    ∃ P' lt' E' l' U', InvA V P' lt' E' l' U' ∧ U + 1 ≤ U' ∧
      (∀ x, V x → sg x = false → x.natAbs ≤ U+1 → P' x) ∧
      (∀ x, P x → P' x) ∧ (∀ x y, lt x y → lt' x y) ∧ (∀ x y, lt' x y → P y → lt x y) := by
  obtain ⟨n, Kf, B, hn, k1, k2, k3, k4, k5⟩ := cuts H E false (U+1+l)
  have C := I.c
  have nl := I.nl
  let A : Int → Prop := fun x => V x ∧ sg x = false ∧ x.natAbs ≤ Kf x
  let Q : Int → Prop := fun x => P x ∨ A x
  -- P together with the small new elements
  let P1 : Int → Prop := fun x => P x ∨ (A x ∧ x.natAbs ≤ KC x)
  let g : Int → Nat := fun x => if x.natAbs ≤ KC x then 0 else 1
  let e : Nat → Nat → Int → Bool := fun i k r =>
    if k < n0 then !E k r else if i = 0 then E k r else if k < n then !E k r else pick P1 k r
  have he : ∀ i j k r, k < n0 → e i k r = e j k r := fun i j k r h => by simp only [e, if_pos h]
  let lB := lex (dg n0 g e)
  let lt' := extN P Q lt lB
  let U' := U + 1 + B
  let l' := n + (2*U' + 1)
  let E' : Nat → Int → Bool := fun k r => if k < n then E k r else !pick P1 k r
  have PQ : ∀ x, P x → Q x := fun x h => Or.inl h
  have QA : ∀ x, Q x → ¬ P x → A x := fun x h h' => h.resolve_left h'
  have dom' : ∀ x y, lt' x y → Q x ∧ Q y := fun x y h => ext_dom PQ h
  have mkB : ∀ x y, Q x → Q y → ¬ P y → (¬ P x → lB x y) → lt' x y := by
    intro x y qx qy hy h
    by_cases hx : P x
    · exact Or.inr (Or.inl ⟨hx, hy, qy⟩)
    · exact Or.inr (Or.inr ⟨hx, hy, qx, qy, h hx⟩)
  have g0 : ∀ {x}, x.natAbs ≤ KC x → g x = 0 := fun h => if_pos h
  have g1 : ∀ {x}, ¬ x.natAbs ≤ KC x → g x = 1 := fun h => if_neg h
  -- reading the block order
  have oLow : ∀ {k x y}, split k x y → k < n0 → (lB x y ↔ bit k x = !E k (cls k x)) := by
    intro k x y hs hk
    have := ord_tree (g := g) he hs (Or.inl hk)
    have e1 : e (g x) k (cls k x) = !E k (cls k x) := if_pos hk
    rw [e1] at this; exact this
  have oSmall : ∀ {k x y}, split k x y → n0 ≤ k → x.natAbs ≤ KC x → y.natAbs ≤ KC y →
      (lB x y ↔ bit k x = E k (cls k x)) := by
    intro k x y hs hk hx hy
    have := ord_tree (g := g) he hs (Or.inr (by rw [g0 hx, g0 hy]))
    have e1 : e (g x) k (cls k x) = E k (cls k x) := by
      rw [g0 hx]; simp only [e, if_neg (show ¬ k < n0 by omega), if_true]
    rw [e1] at this; exact this
  have oBig : ∀ {k x y}, split k x y → n0 ≤ k → k < n → ¬ x.natAbs ≤ KC x → ¬ y.natAbs ≤ KC y →
      (lB x y ↔ bit k x = !E k (cls k x)) := by
    intro k x y hs hk hkn hx hy
    have := ord_tree (g := g) he hs (Or.inr (by rw [g1 hx, g1 hy]))
    have e1 : e (g x) k (cls k x) = !E k (cls k x) := by
      rw [g1 hx]; simp only [e, if_neg (show ¬ k < n0 by omega), if_pos hkn]; simp
    rw [e1] at this; exact this
  have oDeep : ∀ {k x y}, split k x y → n ≤ k → ¬ x.natAbs ≤ KC x → ¬ y.natAbs ≤ KC y →
      (lB x y ↔ bit k x = pick P1 k (cls k x)) := by
    intro k x y hs hk hx hy
    have := ord_tree (g := g) he hs (Or.inr (by rw [g1 hx, g1 hy]))
    have e1 : e (g x) k (cls k x) = pick P1 k (cls k x) := by
      rw [g1 hx]; simp only [e, if_neg (show ¬ k < n0 by omega), if_neg (show ¬ k < n by omega)]; simp
    rw [e1] at this; exact this
  -- a large element is not followed by a small one of the same class
  have oGrp : ∀ {k x y}, split k x y → n0 ≤ k → lB x y → ¬ x.natAbs ≤ KC x → ¬ y.natAbs ≤ KC y := by
    intro k x y hs hk h hx hy
    have := (ord_grp (g := g) he hs hk (by rw [g1 hx, g0 hy]; decide)).1 h
    rw [g1 hx, g0 hy] at this; omega
  have oSB : ∀ {k x y}, split k x y → n0 ≤ k → x.natAbs ≤ KC x → ¬ y.natAbs ≤ KC y → lB x y := by
    intro k x y hs hk hx hy
    exact (ord_grp (g := g) he hs hk (by rw [g0 hx, g1 hy]; decide)).2 (by rw [g0 hx, g1 hy]; decide)
  have eL' : ∀ {k r}, k < n → E' k r = E k r := fun h => if_pos h
  have eH' : ∀ {k r}, n ≤ k → E' k r = !pick P1 k r := fun h => if_neg (by omega)
  have P1U : ∀ z, P1 z → z.natAbs ≤ U := by
    intro z hz
    rcases hz with h | h
    · exact C.bd z h
    · have := I.KU z; omega
  have pk : ∀ {k z}, n ≤ k → P1 z → pick P1 k (cls k z) = bit k z := fun hk hz =>
    pick_eq hz (fun y hy hc => sepU C.sep (by omega) (P1U _ hy) (P1U _ hz) hc)
  have small_split : ∀ {k x y}, split k x y → x.natAbs ≤ U → y.natAbs ≤ U → k < l := by
    intro k x y hs hx hy
    apply Classical.byContradiction; intro h
    have := sepU C.sep (by omega) hx hy hs.1
    subst this; have := hs.2; revert this; cases bit k x <;> simp
  have KCs : ∀ {k x y}, n0 ≤ k → cls k x = cls k y → KC x = KC y := fun hk hc => I.KCc _ _ (cls_mono hk hc)
  -- (S)
  have S : ∀ k y x, k < n → A y → V x → sg x = false → cls k x = cls k y → bit k y = E k (cls k y) →
      x.natAbs ≤ 2 * y.natAbs + U → bit k x = !bit k y → A x := by
    intro k y x hk ay vx sx hc h1 h3 h2
    refine ⟨vx, sx, k5 k x y hk hc ?_ ?_ ay.2.2 (by omega)⟩
    · show bit k y ≠ !E k (cls k y)
      rw [h1]; cases E k (cls k y) <;> simp
    · show bit k x = !E k (cls k y)
      rw [h2, h1]
  -- two elements in list order inside a new ball
  have inB : ∀ a b k, n ≤ k → lt' a b → split k a b →
      ¬ P b ∧ ¬ b.natAbs ≤ KC b ∧ bit k a = pick P1 k (cls k a) := by
    intro a b k hk hab hs
    have hb : ¬ P b := by
      intro hb
      have := ext_toP hab hb
      have := small_split hs (C.bd _ this.1) (C.bd _ hb)
      omega
    have ha' : P a ∨ a.natAbs ≤ KC a → P1 a := by
      intro h
      by_cases ha : P a
      · exact Or.inl ha
      · exact Or.inr ⟨QA a (dom' _ _ hab).1 ha, h.resolve_left ha⟩
    have hbK : ¬ b.natAbs ≤ KC b := by
      intro hbs
      have hbU : b.natAbs ≤ U := by have := I.KU b; omega
      have : P1 a := by
        apply ha'
        by_cases ha : P a
        · exact Or.inl ha
        · refine Or.inr ?_
          apply Classical.byContradiction; intro hn
          exact oGrp hs (by omega) (ext_toB hab ha).2 hn hbs
      have := small_split hs (P1U a this) hbU
      omega
    refine ⟨hb, hbK, ?_⟩
    by_cases h : P a ∨ a.natAbs ≤ KC a
    · exact (pk hk (ha' h)).symm
    · exact (oDeep hs hk (fun h' => h (Or.inr h')) hbK).1 (ext_toB hab (fun h' => h (Or.inl h'))).2
  have I1' : ∀ a b, lt' a b → lt' b (2*b-a) → V (3*b-2*a) → lt' (3*b-2*a) (2*b-a) := by
    intro a b hab hbc hd
    have hne : a ≠ b := by intro h; subst h; exact ext_irr C.irr (lex_irr _) _ hab
    obtain ⟨k, h1, h2, h3⟩ := ap_split hne
    have qa := (dom' _ _ hab).1
    have qb := (dom' _ _ hab).2
    have qc := (dom' _ _ hbc).2
    by_cases hcP : P (2*b-a)
    · have x1 := ext_toP hbc hcP
      have x2 := ext_toP hab x1.1
      have h := C.I1 a b x2.2 x1.2 hd
      exact Or.inl ⟨(C.dom _ _ h).1, hcP, h⟩
    have hcA := QA _ qc hcP
    have hcs := hcA.2.1
    have cb : cls k (2*b-a) = cls k a := h2.1.symm.trans h1.1.symm
    have cd : cls k (3*b-2*a) = cls k (2*b-a) := h3.1.symm
    by_cases hk : n ≤ k
    · exfalso
      have a1 := (inB _ _ _ hk hab h1).2.2
      have a2 := (inB _ _ _ hk hbc h2).2.2
      rw [← h1.1] at a2
      exact bx' h1.2 a1 a2
    have hk : k < n := by omega
    by_cases hdP : P (3*b-2*a)
    · exact Or.inr (Or.inl ⟨hdP, hcP, qc⟩)
    cases hds : sg (3*b-2*a) with
    | true =>
      exfalso
      rw [sg_f] at hcs
      have hds' := hds
      rw [sg_t] at hds'
      by_cases haP : P a
      · apply hdP
        exact I.I3 a _ haP (by rw [sg_f]; omega) hd hds (by omega)
      · have a1 := ext_toB hab haP
        have a2 := ext_toB hbc a1.1
        by_cases hk0 : k < n0
        · have b1 := (oLow h1 hk0).1 a1.2
          have b2 := (oLow h2 hk0).1 a2.2
          rw [← h1.1] at b2
          exact bx' h1.2 b1 b2
        · have hk0 : n0 ≤ k := by omega
          have kab := KCs hk0 h1.1
          have kac := KCs hk0 cb
          by_cases hs : a.natAbs ≤ KC a
          · have b1 := (oSmall h1 hk0 hs (by omega)).1 a1.2
            have b2 := (oSmall h2 hk0 (by omega) (by omega)).1 a2.2
            rw [← h1.1] at b2
            exact bx' h1.2 b1 b2
          · have hbs := oGrp h1 hk0 a1.2 hs
            have hcs := oGrp h2 hk0 a2.2 hbs
            have b1 := (oBig h1 hk0 hk hs hbs).1 a1.2
            have b2 := (oBig h2 hk0 hk hbs hcs).1 a2.2
            rw [← h1.1] at b2
            exact bx' h1.2 b1 b2
    | false =>
      have hdn := sg_f.1 hds
      have hcn := sg_f.1 hcs
      -- size of d
      have hsz : (3*b-2*a).natAbs ≤ 2 * (2*b-a).natAbs + U := by
        by_cases hbP : P b
        · have := C.bd b hbP; omega
        · have := sg_f.1 (QA b qb hbP).2.1; omega
      by_cases hk0 : k < n0
      · have hpb : bit k b = !E k (cls k b) := by
          by_cases hbP : P b
          · have := I.I2 a b k hk0 (ext_toP hab hbP).2 h1 hcA.1 hd hcP hdP (hcs.trans hds.symm)
            rw [hcs, h1.1] at this; exact this
          · exact (oLow h2 hk0).1 (ext_toB hbc hbP).2
        have hpc : bit k (2*b-a) = E k (cls k (2*b-a)) := by
          rw [← h2.1, h2.2, hpb]; simp
        have hdA := S k _ _ hk hcA hd hds cd hpc hsz h3.2
        refine mkB _ _ (Or.inr hdA) qc hcP (fun _ => (oLow (split_symm h3) hk0).2 ?_)
        rw [h3.2, hpc, cd]
      · have hk0 : n0 ≤ k := by omega
        have kab := KCs hk0 h1.1
        have kac := KCs hk0 cb
        have kcd := KCs hk0 cd
        -- before a small element (or in P) means small
        have smb : ∀ {x y}, split k x y → lt' x y → (P y ∨ y.natAbs ≤ KC y) → x.natAbs ≤ KC x := by
          intro x y hs hxy hy
          by_cases hx : P x
          · exact I.inK x hx
          · have := ext_toB hxy hx
            apply Classical.byContradiction; intro hn
            exact oGrp hs hk0 this.2 hn (hy.resolve_left this.1)
        by_cases hcS : (2*b-a).natAbs ≤ KC (2*b-a)
        · have hbS := smb h2 hbc (Or.inr hcS)
          have haS := smb h1 hab (Or.inr hbS)
          have hdS : (3*b-2*a).natAbs ≤ KC (3*b-2*a) := by
            apply Classical.byContradiction; intro hn
            have := I.win _ hd hds (by omega)
            omega
          have hpb : bit k b = E k (cls k b) := by
            by_cases hbP : P b
            · rw [← h1.1]; exact I.I2' a b k hk0 (ext_toP hab hbP).2 h1
            · exact (oSmall h2 hk0 hbS hcS).1 (ext_toB hbc hbP).2
          have hdA : A (3*b-2*a) := ⟨hd, hds, by have := k1 (3*b-2*a); have := I.KU (3*b-2*a); omega⟩
          refine mkB _ _ (Or.inr hdA) qc hcP (fun _ => (oSmall (split_symm h3) hk0 hdS hcS).2 ?_)
          rw [h3.2, h2.2, hpb, cd, ← h2.1]; simp
        · have hcW := I.win _ hcA.1 hcs (by omega)
          by_cases hpc : bit k (2*b-a) = E k (cls k (2*b-a))
          · have hdA := S k _ _ hk hcA hd hds cd hpc hsz h3.2
            refine mkB _ _ (Or.inr hdA) qc hcP (fun _ => ?_)
            by_cases hdS : (3*b-2*a).natAbs ≤ KC (3*b-2*a)
            · exact oSB (split_symm h3) hk0 hdS hcS
            · refine (oBig (split_symm h3) hk0 hk hdS hcS).2 ?_
              rw [h3.2, hpc, cd]
          · exfalso
            have hpb : bit k b = E k (cls k b) := by
              apply Classical.byContradiction; intro h
              apply hpc; rw [← h2.1]; exact bx h2.2 h
            have hbS : b.natAbs ≤ KC b := by
              by_cases hbP : P b
              · exact I.inK b hbP
              · apply Classical.byContradiction; intro hn
                have := (oBig h2 hk0 hk hn hcS).1 (ext_toB hbc hbP).2
                rw [hpb] at this; revert this; cases E k (cls k b) <;> simp
            have haS := smb h1 hab (Or.inr hbS)
            omega
  have F' : ∀ k a b, Q a → V b → sg b = sg a → cls k b = cls k a → 2 * b.natAbs ≤ a.natAbs →
      (k < l' → bit k a ≠ pf E' (sg a) k (cls k a) ∧ bit k b = pf E' (sg a) k (cls k a)) → Q b := by
    intro k a b qa vb hs hc hle hp
    by_cases haP : P a
    · refine Or.inl (C.F k a b haP vb hs hc hle (fun hk => ?_))
      have := hp (by omega)
      have e1 : pf E' (sg a) k (cls k a) = pf E (sg a) k (cls k a) := by unfold pf; rw [eL' (by omega)]
      rw [e1] at this; exact this
    · have aA := QA a qa haP
      by_cases hk : k < n
      · have := hp (by omega)
        have e1 : pf E' (sg a) k (cls k a) = !E k (cls k a) := by unfold pf; rw [aA.2.1, eL' hk]; rfl
        rw [e1] at this
        have h1 : bit k a = E k (cls k a) := by
          have := this.1; revert this; cases bit k a <;> cases E k (cls k a) <;> simp
        exact Or.inr (S k a b hk aA vb (hs.trans aA.2.1) hc h1 (by omega) (by rw [this.2, h1]))
      · have := k3 b a (cls_mono (by omega) hc)
        have := aA.2.2
        exact Or.inr ⟨vb, hs.trans aA.2.1, by omega⟩
  have bd' : ∀ x, Q x → x.natAbs ≤ U' := by
    intro x hx
    rcases hx with h | h
    · have := C.bd x h; omega
    · have := k2 x; have := h.2.2; omega
  have sep' : 2*U' < 2^l' := by
    have := lt2 (2*U'+1)
    have := npow_mono (show 2*U'+1 ≤ l' by omega)
    omega
  have QV : ∀ x, Q x → V x := fun x h => h.elim (C.sub x) (fun h => h.1)
  refine ⟨Q, lt', E', l', U', ⟨⟨dom', ext_irr C.irr (lex_irr _), ext_trans C.trans PQ (fun x y z h h' => lex_trans _ h h'),
    ext_total C.total (fun x y h => ord_total he h), QV, bd', sep', I1', F'⟩, ?_, ?_⟩, by omega,
    fun x vx sx h => Or.inr ⟨vx, sx, by have := k1 x; omega⟩, PQ, ?_, fun x y h hy => (ext_toP h hy).2⟩
  · -- I2 everywhere
    intro a b k hab h1 hc hd hcQ hdQ hcd
    obtain ⟨h2, h3⟩ := split_ap h1
    have qa := (dom' _ _ hab).1
    have qb := (dom' _ _ hab).2
    have cb : cls k (2*b-a) = cls k a := h2.1.symm.trans h1.1.symm
    -- small negative c is listed
    have cbig : sg (2*b-a) = false → ¬ (2*b-a).natAbs ≤ KC (2*b-a) := by
      intro hs h
      exact hcQ (Or.inr ⟨hc, hs, by have := k1 (2*b-a); have := I.KU (2*b-a); omega⟩)
    by_cases hbP : P b
    · have x1 := ext_toP hab hbP
      have hkl := small_split h1 (C.bd _ x1.1) (C.bd _ hbP)
      have ee : pf E' (sg (2*b-a)) k (cls k a) = pf E (sg (2*b-a)) k (cls k a) := by
        unfold pf; rw [eL' (by omega)]
      rw [ee]
      by_cases hk0 : k < n0
      · exact I.I2 a b k hk0 x1.2 h1 hc hd (fun h => hcQ (PQ _ h)) (fun h => hdQ (PQ _ h)) hcd
      · have hk0 : n0 ≤ k := by omega
        cases hcs : sg (2*b-a) with
        | true => exact I.I2' a b k hk0 x1.2 h1
        | false =>
          exfalso
          have := I.inK a x1.1
          have := I.inK b hbP
          have := KCs hk0 h1.1
          have := KCs hk0 cb
          have h := cbig hcs
          have := I.win _ hc hcs (by omega)
          omega
    have hbA := QA _ qb hbP
    have bs := hbA.2.1
    have bn := sg_f.1 bs
    by_cases hk : n ≤ k
    · have hp := inB a b k hk hab h1
      cases hcs : sg (2*b-a) with
      | true =>
        show bit k b = E' k (cls k a)
        rw [eH' hk, ← hp.2.2]; exact h1.2
      | false =>
        exfalso
        have e1 := k3 a b (cls_mono hk h1.1)
        have e2 := k3 (2*b-a) a (cls_mono hk cb)
        have h4 := hbA.2.2
        have h5 : a.natAbs ≤ Kf a := by
          by_cases haP : P a
          · have := C.bd a haP; have := k1 a; omega
          · exact (QA a qa haP).2.2
        have h6 : ¬ (2*b-a).natAbs ≤ Kf (2*b-a) := fun h => hcQ (Or.inr ⟨hc, hcs, h⟩)
        have := k4 _ hc hcs (by omega)
        omega
    have hk : k < n := by omega
    have ee : pf E' (sg (2*b-a)) k (cls k a) = pf E (sg (2*b-a)) k (cls k a) := by unfold pf; rw [eL' hk]
    rw [ee]
    cases hcs : sg (2*b-a) with
    | false =>
      show bit k b = !E k (cls k a)
      apply Classical.byContradiction; intro hne
      have hpb : bit k b = E k (cls k b) := by
        rw [← h1.1]; revert hne; cases bit k b <;> cases E k (cls k a) <;> simp
      refine hcQ (Or.inr (S k b _ hk hbA hc hcs h2.1.symm hpb ?_ h2.2))
      have cn := sg_f.1 hcs
      by_cases haP : P a
      · have := C.bd a haP; omega
      · have := sg_f.1 (QA a qa haP).2.1; omega
    | true =>
      show bit k b = E k (cls k a)
      have cp := sg_t.1 hcs
      have an : sg a = false := by rw [sg_f]; omega
      by_cases hk0 : k < n0
      · apply Classical.byContradiction; intro hne
        have hpa : bit k a = E k (cls k a) := by
          have := h1.2; revert hne this
          cases bit k a <;> cases bit k b <;> cases E k (cls k a) <;> simp
        by_cases haP : P a
        · refine hbP (C.F k a b haP hbA.1 (bs.trans an.symm) h1.1.symm (by omega) (fun _ => ?_))
          rw [an]
          show bit k a ≠ !E k (cls k a) ∧ bit k b = !E k (cls k a)
          rw [h1.2, hpa]; exact ⟨by cases E k (cls k a) <;> simp, rfl⟩
        · have := (oLow h1 hk0).1 (ext_toB hab haP).2
          rw [hpa] at this; revert this; cases E k (cls k a) <;> simp
      · have hk0 : n0 ≤ k := by omega
        have := KCs hk0 cb
        have hcK : ¬ (2*b-a).natAbs ≤ KC (2*b-a) := fun h => hcQ (PQ _ (I.pos _ hc hcs h))
        have haK : ¬ a.natAbs ≤ KC a := by omega
        have haP : ¬ P a := fun h => haK (I.inK a h)
        have hbK := oGrp h1 hk0 (ext_toB hab haP).2 haK
        have := (oBig h1 hk0 hk haK hbK).1 (ext_toB hab haP).2
        rw [h1.2, this]; simp
  · -- I3
    intro a x qa sa vx sx h
    have haP : P a := by
      apply Classical.byContradiction; intro hn
      have := (QA a qa hn).2.1; rw [sa] at this; exact absurd this (by decide)
    have := C.bd a haP
    exact Or.inr ⟨vx, sx, by have := k1 x; omega⟩
  · intro x y h; have := C.dom _ _ h; exact Or.inl ⟨this.1, this.2, h⟩

structure StD (V : Int → Prop) where
  P : Int → Prop
  lt : Int → Int → Prop
  E : Nat → Int → Bool
  l : Nat
  U : Nat
  inv : InvA V P lt E l U

theorem startD (V : Int → Prop) : InvA V (fun _ => False) (fun _ _ => False) (fun _ _ => true) 0 0 where
  c := { dom := fun _ _ h => h.elim, irr := fun _ h => h, trans := fun _ _ _ h => h.elim, total := fun _ _ h => h.elim,
         sub := fun _ h => h.elim, bd := fun _ h => h.elim, sep := by decide, I1 := fun _ _ h => h.elim,
         F := fun _ _ _ h => h.elim }
  I2 := fun _ _ _ h => h.elim
  I3 := fun _ _ h => h.elim

/-- **Theorem D** (merge-3): (H) implies a listing of type ω without monotone 4AP. (H) concerns only the
    negative elements of V; the nonnegative part is arbitrary. -/
theorem theoremD (V : Int → Prop) (hV : Infinite V) (H : HypH V) : ∃ f : Nat → Int, Lists f V ∧ No4AP f := by
  have hs : ∀ s : StD V, ∃ s' : StD V, s.U + 1 ≤ s'.U ∧ (∀ x, V x → x.natAbs ≤ s.U+1 → s'.P x) ∧
      (∀ x, s.P x → s'.P x) ∧ (∀ x y, s.lt x y → s'.lt x y) ∧ (∀ x y, s'.lt x y → s.P y → s.lt x y) := by
    intro s
    obtain ⟨P1, lt1, E1, l1, U1, n0, KC, J, a1, a2, a3, a4, a5⟩ := stageA H s.inv
    obtain ⟨P2, lt2, E2, l2, U2, J', b1, b2, b3, b4, b5⟩ := stageB H J
    refine ⟨⟨P2, lt2, E2, l2, U2, J'⟩, by simp only; omega, fun x vx hx => ?_, fun x h => b3 x (a3 x h),
      fun x y h => b4 x y (a4 x y h), fun x y h hy => a5 x y (b5 x y h (a3 y hy)) hy⟩
    cases h : sg x with
    | true => exact b3 x (a2 x vx h hx)
    | false => exact b2 x vx h (by omega)
  obtain ⟨nx, hnx⟩ := Classical.axiomOfChoice hs
  let q : Nat → StD V := fun n => Nat.rec ⟨_, _, _, _, _, startD V⟩ (fun _ x => nx x) n
  have qs := fun n => hnx (q n)
  have qM : ∀ n : Nat, n ≤ (q n).U := by
    intro n
    induction n with
    | zero => exact Nat.zero_le _
    | succ n ih => exact Nat.le_trans (Nat.succ_le_succ ih) (qs n).1
  have mP : ∀ m n, m ≤ n → ∀ x, (q m).P x → (q n).P x := by
    intro m n h
    induction h with
    | refl => exact fun _ h => h
    | @step n _ ih => exact fun x hx => (qs n).2.2.1 x (ih x hx)
  have mL : ∀ m n, m ≤ n → ∀ x y, (q m).lt x y → (q n).lt x y := by
    intro m n h
    induction h with
    | refl => exact fun _ _ h => h
    | @step n _ ih => exact fun x y hx => (qs n).2.2.2.1 x y (ih x y hx)
  have mI : ∀ m n, m ≤ n → ∀ x y, (q n).lt x y → (q m).P y → (q m).lt x y := by
    intro m n h
    induction h with
    | refl => exact fun _ _ h _ => h
    | @step n hle ih => exact fun x y hx hy => ih x y ((qs n).2.2.2.2 x y hx (mP _ _ hle y hy)) hy
  have cov : ∀ x, V x → ∃ n, (q n).P x := fun x hx =>
    ⟨x.natAbs+1, (qs x.natAbs).2.1 x hx (by have := qM x.natAbs; omega)⟩
  let L : Int → Int → Prop := fun x y => ∃ n, (q n).lt x y
  have Ldom : ∀ x y, L x y → V x ∧ V y := by
    intro x y ⟨n, h⟩; have := (q n).inv.c.dom _ _ h
    exact ⟨(q n).inv.c.sub x this.1, (q n).inv.c.sub y this.2⟩
  have Lirr : ∀ x, ¬ L x x := fun x ⟨n, h⟩ => (q n).inv.c.irr x h
  have Ltrans : ∀ x y z, L x y → L y z → L x z := by
    intro x y z ⟨m, h1⟩ ⟨n, h2⟩
    exact ⟨m+n, (q _).inv.c.trans _ _ _ (mL m _ (by omega) _ _ h1) (mL n _ (by omega) _ _ h2)⟩
  have Ltotal : ∀ x y, V x → V y → x ≠ y → L x y ∨ L y x := by
    intro x y hx hy hne
    obtain ⟨m, h1⟩ := cov x hx
    obtain ⟨n, h2⟩ := cov y hy
    rcases (q (m+n)).inv.c.total x y (mP m _ (by omega) _ h1) (mP n _ (by omega) _ h2) hne with h | h
    · exact Or.inl ⟨_, h⟩
    · exact Or.inr ⟨_, h⟩
  have Lini : ∀ x y n, L x y → (q n).P y → (q n).lt x y := by
    intro x y n ⟨m, h⟩ hy
    rcases Nat.le_total m n with h' | h'
    · exact mL m n h' _ _ h
    · exact mI n m h' _ _ h hy
  have Lfin : ∀ y, V y → ∃ l : List Int, ∀ x, L x y → x ∈ l := by
    intro y hy
    obtain ⟨n, hn⟩ := cov y hy
    exact ⟨box (q n).U, fun x hx => mem_box _ _ ((q n).inv.c.bd x ((q n).inv.c.dom _ _ (Lini x y n hx hn)).1)⟩
  have Lnomax : ∀ x, V x → ∃ y, L x y := by
    intro x hx
    obtain ⟨n, hn⟩ := cov x hx
    obtain ⟨y, hy, hyM⟩ := hV (q n).U
    have hnP : ¬ (q n).P y := fun h => by have := (q n).inv.c.bd _ h; omega
    rcases Ltotal x _ hx hy (fun e => hnP (e ▸ hn)) with h | h
    · exact ⟨_, h⟩
    · exact absurd ((q n).inv.c.dom _ _ (Lini _ _ n h hn)).1 hnP
  obtain ⟨x0, hx0, _⟩ := hV 0
  obtain ⟨f, f1, f2, f3⟩ := enum Ldom Lirr Ltrans Ltotal Lfin ⟨x0, hx0⟩ Lnomax
  refine ⟨f, ⟨?_, fun x => ⟨f2 x, fun ⟨n, h⟩ => h ▸ f1 n⟩⟩, ?_⟩
  · intro i j h
    rcases Nat.lt_trichotomy i j with h' | h' | h'
    · exact absurd (f3 _ _ h') (by rw [h]; exact Lirr _)
    · exact h'
    · exact absurd (f3 _ _ h') (by rw [h]; exact Lirr _)
  · intro a d i j k l _ hij hjk hkl ⟨e1, e2, e3, e4⟩
    have l1 := f3 _ _ hij
    have l2 := f3 _ _ hjk
    have l3 := f3 _ _ hkl
    have xd := f1 l
    rw [e1, e2] at l1; rw [e2, e3] at l2; rw [e3, e4] at l3; rw [e4] at xd
    obtain ⟨m, h1⟩ := l1
    obtain ⟨n, h2⟩ := l2
    have h1 := mL m (m+n) (by omega) _ _ h1
    have h2 := mL n (m+n) (by omega) _ _ h2
    have ec : a + 2*d = 2*(a+d) - a := by omega
    have ed : a + 3*d = 3*(a+d) - 2*a := by omega
    rw [ec] at h2 l3; rw [ed] at l3 xd
    exact Lirr _ (Ltrans _ _ _ ⟨_, (q (m+n)).inv.c.I1 _ _ h1 h2 xd⟩ l3)



/-! ## An explicit S of natural density one -/

/-- lv j = ⌊log₄ (j+1)⌋ -/
def lv : Nat → Nat
  | 0 => 0
  | j+1 => if 4^(lv j + 1) ≤ j+2 then lv j + 1 else lv j

theorem four_pos (n : Nat) : 1 ≤ 4^n := Nat.pos_pow_of_pos n (by decide)
theorem four_mono {a b : Nat} (h : a ≤ b) : 4^a ≤ 4^b := Nat.pow_le_pow_right (by decide) h

theorem lv_spec : ∀ j, 4^(lv j) ≤ j+1 ∧ j+1 < 4^(lv j + 1) := by
  intro j
  induction j with
  | zero => exact ⟨by decide, by decide⟩
  | succ j ih =>
    simp only [lv]
    by_cases h : 4^(lv j + 1) ≤ j+2
    · rw [if_pos h]
      have : 4^(lv j + 1 + 1) = 4^(lv j + 1) * 4 := Nat.pow_succ _ _
      exact ⟨h, by omega⟩
    · rw [if_neg h]; exact ⟨by omega, by omega⟩

theorem lv_eq {j n : Nat} (h1 : 4^n ≤ j+1) (h2 : j+1 < 4^(n+1)) : lv j = n := by
  have h := lv_spec j
  rcases Nat.lt_trichotomy (lv j) n with a | a | a
  · have := four_mono (show lv j + 1 ≤ n from a); omega
  · exact a
  · have := four_mono (show n + 1 ≤ lv j from a); omega

/-- deleted: s in the window (100^j, 4·100^j] with −s ≡ j mod 2^(lv j), some j -/
def Del (s : Nat) : Prop := ∃ j : Nat, 100^j < s ∧ s ≤ 4 * 100^j ∧ cls (lv j) (-(s:Int)) = cls (lv j) (j:Int)

/-- the explicit set S -/
def SD (s : Nat) : Prop := 1 ≤ s ∧ ¬ Del s

theorem hund (j : Nat) : 100^(j+1) = 100 * 100^j := by rw [Nat.pow_succ, Nat.mul_comm]
theorem hund_mono {a b : Nat} (h : a ≤ b) : 100^a ≤ 100^b := Nat.pow_le_pow_right (by decide) h
theorem hund_ge (j : Nat) : j < 100^j := by
  have a := lt2 j
  have b : 2^j ≤ 100^j := Nat.pow_le_pow_left (by decide) j
  omega

/-- N₀ ∪ (−S) -/
def VS (x : Int) : Prop := 0 ≤ x ∨ ∃ s : Nat, SD s ∧ x = -(s:Int)

theorem hypH_VS : HypH VS := by
  intro N
  let J : Nat → Int → Nat := fun i r => 4^N + i * 2^N + (cls N r).toNat
  have hm := two_pow_pos N
  have hc := cast2 N
  have hr : ∀ r, 0 ≤ cls N r ∧ cls N r < (2:Int)^N := fun r =>
    ⟨Int.emod_nonneg r (by omega), Int.emod_lt_of_pos r hm⟩
  refine ⟨N, Nat.le_refl _, fun i r => 100^(J i r), ?_, ?_, ?_⟩
  · intro i r _
    have a := hund_ge (J i r)
    have b := lt2 N
    have c : 2^N ≤ 4^N := Nat.pow_le_pow_left (by decide) N
    have d : 4^N ≤ J i r := by show 4^N ≤ 4^N + i * 2^N + (cls N r).toNat; omega
    show N ≤ 100^(J i r)
    omega
  · intro i i' r r' h _
    have a : (i+1) * 2^N ≤ i' * 2^N := Nat.mul_le_mul_right _ h
    rw [Nat.add_mul] at a
    have b := (hr r).2
    have : J i r + 1 ≤ J i' r' := by
      show 4^N + i * 2^N + (cls N r).toNat + 1 ≤ 4^N + i' * 2^N + (cls N r').toNat
      omega
    have := hund_mono this
    rw [hund] at this
    show 3 * 100^(J i r) ≤ 100^(J i' r')
    omega
  · intro i x hi vx sx h
    change 100^(J i (cls N x)) < x.natAbs at h
    show 4 * 100^(J i (cls N x)) < x.natAbs
    have xn := sg_f.1 sx
    obtain ⟨s, hs, hxs⟩ := vx.resolve_left (by omega)
    have e1 : x.natAbs = s := by omega
    rw [e1] at h ⊢
    apply Classical.byContradiction; intro hn
    apply hs.2
    have hh := hr (cls N x)
    refine ⟨J i (cls N x), h, by omega, ?_⟩
    have a : (i+1) * 2^N ≤ 2^N * 2^N := Nat.mul_le_mul_right _ hi
    rw [Nat.add_mul] at a
    have b : 4^N = 2^N * 2^N := by rw [← Nat.mul_pow]
    have hl : lv (J i (cls N x)) = N := by
      apply lv_eq
      · show 4^N ≤ 4^N + i * 2^N + (cls N (cls N x)).toNat + 1; omega
      · show 4^N + i * 2^N + (cls N (cls N x)).toNat + 1 < 4^(N+1)
        rw [Nat.pow_succ]; omega
    rw [hl, ← hxs]
    have e : ((J i (cls N x) : Nat) : Int) = cls N x + (2:Int)^N * ((2:Int)^N + i) := by
      show ((4^N + i * 2^N + (cls N (cls N x)).toNat : Nat) : Int) = _
      rw [b, Int.mul_add, Int.mul_comm _ (i:Int), cls_cls]
      have := (hr x).1
      simp only [Int.ofNat_add, Int.ofNat_mul, hc, Int.toNat_of_nonneg this]
      omega
    rw [e]
    unfold cls
    rw [Int.add_mul_emod_self_left, Int.emod_emod]

theorem VS_listing : ∃ f : Nat → Int, Lists f VS ∧ No4AP f :=
  theoremD VS (fun N => ⟨(N:Int)+1, Or.inl (by omega), by omega⟩) hypH_VS

/-! ### counting -/

/-- number of s with 1 ≤ s ≤ X and p s -/
noncomputable def cntN (p : Nat → Prop) : Nat → Nat
  | 0 => 0
  | X+1 => cntN p X + (if p (X+1) then 1 else 0)

theorem cnt_compl : ∀ X, cntN SD X + cntN Del X = X := by
  intro X
  induction X with
  | zero => rfl
  | succ X ih =>
    simp only [cntN]
    by_cases h : Del (X+1)
    · have : ¬ SD (X+1) := fun h' => h'.2 h
      rw [if_pos h, if_neg this]; omega
    · have : SD (X+1) := ⟨by omega, h⟩
      rw [if_neg h, if_pos this]; omega

/-- between 100^j and 100^(j+1) only window j deletes -/
theorem del_in {j s : Nat} (h1 : 100^j < s) (h2 : s ≤ 100^(j+1)) (h : Del s) :
    s ≤ 4 * 100^j ∧ cls (lv j) (-(s:Int)) = cls (lv j) (j:Int) := by
  obtain ⟨i, a, b, c⟩ := h
  have : i = j := by
    rcases Nat.lt_trichotomy i j with h | h | h
    · have := hund_mono (show i+1 ≤ j from h); rw [hund] at this; omega
    · exact h
    · have := hund_mono (show j+1 ≤ i from h); omega
  subst this; exact ⟨b, c⟩

theorem cnt_win (j : Nat) : ∀ t, t ≤ 3 * 100^j → ∃ c, cntN Del (100^j + t) = cntN Del (100^j) + c ∧
    (c = 0 ∨ ∃ d s, c = d+1 ∧ s ≤ 100^j + t ∧ cls (lv j) (-(s:Int)) = cls (lv j) (j:Int) ∧
      d * 2^(lv j) + 100^j + 1 ≤ s) := by
  intro t
  induction t with
  | zero => intro _; exact ⟨0, rfl, Or.inl rfl⟩
  | succ t ih =>
    intro ht
    obtain ⟨c, h1, h2⟩ := ih (by omega)
    have e : cntN Del (100^j + (t+1)) = cntN Del (100^j + t) + (if Del (100^j + t + 1) then 1 else 0) := rfl
    by_cases h : Del (100^j + t + 1)
    · rw [if_pos h] at e
      have hw := (del_in (j := j) (by omega) (by rw [hund]; omega) h).2
      refine ⟨c+1, by omega, Or.inr ?_⟩
      rcases h2 with h2 | ⟨d, s, d1, d2, d3, d4⟩
      · exact ⟨0, 100^j+t+1, by omega, by omega, hw, by omega⟩
      · refine ⟨d+1, 100^j+t+1, by omega, by omega, hw, ?_⟩
        have := far (hw.trans d3.symm) (by omega)
        rw [Nat.add_mul]
        omega
    · rw [if_neg h] at e
      refine ⟨c, by omega, h2.imp id ?_⟩
      intro ⟨d, s, d1, d2, d3, d4⟩
      exact ⟨d, s, d1, by omega, d3, d4⟩

theorem cnt_rest (j : Nat) : ∀ t, 4 * 100^j + t ≤ 100^(j+1) → cntN Del (4 * 100^j + t) = cntN Del (4 * 100^j) := by
  intro t
  induction t with
  | zero => intro _; rfl
  | succ t ih =>
    intro ht
    have e : cntN Del (4 * 100^j + (t+1)) = cntN Del (4 * 100^j + t) + (if Del (4 * 100^j + t + 1) then 1 else 0) := rfl
    have : ¬ Del (4 * 100^j + t + 1) := fun h => by
      have := (del_in (j := j) (by omega) (by omega) h).1; omega
    rw [e, if_neg this, ih (by omega), Nat.add_zero]

/-- one scale -/
theorem scale1 {q C j : Nat} (hq : q ≤ 2^(lv j)) (hq' : q ≤ 100^j) (h : q * cntN Del (100^j) + q ≤ 100^j + C) :
    (∀ X, 100^j ≤ X → X ≤ 100^(j+1) → q * cntN Del X ≤ X + C) ∧
    q * cntN Del (100^(j+1)) + q ≤ 100^(j+1) + C := by
  have w : ∀ t, t ≤ 3 * 100^j → q * cntN Del (100^j + t) ≤ 100^j + t + C := by
    intro t ht
    obtain ⟨c, h1, h2⟩ := cnt_win j t ht
    rw [h1, Nat.mul_add]
    rcases h2 with h2 | ⟨d, s, d1, d2, _, d4⟩
    · subst h2; omega
    · have a : d * q ≤ d * 2^(lv j) := Nat.mul_le_mul_left _ hq
      rw [d1, Nat.mul_add, Nat.mul_comm q d]; omega
  have w4 := w (3 * 100^j) (Nat.le_refl _)
  have e4 : 100^j + 3 * 100^j = 4 * 100^j := by omega
  rw [e4] at w4
  have hh := hund j
  constructor
  · intro X h1 h2
    by_cases h3 : X ≤ 4 * 100^j
    · have := w (X - 100^j) (by omega)
      have e : 100^j + (X - 100^j) = X := by omega
      rw [e] at this; exact this
    · have := cnt_rest j (X - 4 * 100^j) (by omega)
      have e : 4 * 100^j + (X - 4 * 100^j) = X := by omega
      rw [e] at this; rw [this]; omega
  · have := cnt_rest j (100^(j+1) - 4 * 100^j) (by omega)
    have e : 4 * 100^j + (100^(j+1) - 4 * 100^j) = 100^(j+1) := by omega
    rw [e] at this; rw [this]; omega

theorem del_sparse (k : Nat) : ∃ X0, ∀ X, X0 ≤ X → 2^k * cntN Del X ≤ X := by
  obtain ⟨q, hqd⟩ : ∃ q, q = 2^(k+1) := ⟨_, rfl⟩
  obtain ⟨J, hJd⟩ : ∃ J, J = 4^(k+1) := ⟨_, rfl⟩
  obtain ⟨C, hC⟩ : ∃ C, C = q * 100^J + q := ⟨_, rfl⟩
  have hJp := hund_ge J
  have hq : ∀ j, J ≤ j → q ≤ 2^(lv j) ∧ q ≤ 100^j := by
    intro j hj
    constructor
    · rw [hqd]; refine npow_mono ?_
      apply Classical.byContradiction; intro h
      have a := (lv_spec j).2
      have b := four_mono (show lv j + 1 ≤ k+1 by omega)
      omega
    · have a := hund_ge j
      have b : 2^(k+1) ≤ 4^(k+1) := Nat.pow_le_pow_left (by decide) _
      omega
  have base : q * cntN Del (100^J) + q ≤ 100^J + C := by
    have := cnt_compl (100^J)
    have := Nat.mul_le_mul_left q (show cntN Del (100^J) ≤ 100^J by omega)
    omega
  have all : ∀ j, J ≤ j → q * cntN Del (100^j) + q ≤ 100^j + C := by
    intro j hj
    induction hj with
    | refl => exact base
    | @step j hj ih => exact (scale1 (hq j hj).1 (hq j hj).2 ih).2
  have loc : ∀ X, 100^J ≤ X → ∃ j, J ≤ j ∧ 100^j ≤ X ∧ X ≤ 100^(j+1) := by
    intro X hX
    induction hX with
    | refl => exact ⟨J, Nat.le_refl _, Nat.le_refl _, hund_mono (Nat.le_succ _)⟩
    | @step X _ ih =>
      obtain ⟨j, a, b, c⟩ := ih
      by_cases h : X + 1 ≤ 100^(j+1)
      · exact ⟨j, a, Nat.le_succ_of_le b, h⟩
      · refine ⟨j+1, by omega, ?_, ?_⟩
        · show 100^(j+1) ≤ X+1; omega
        · have := hund (j+1); have := hund_ge (j+1); show X+1 ≤ 100^(j+1+1); omega
  refine ⟨100^J + C, fun X hX => ?_⟩
  obtain ⟨j, a, b, c⟩ := loc X (Nat.le_trans (Nat.le_add_right _ _) hX)
  have h := (scale1 (hq j a).1 (hq j a).2 (all j a)).1 X b c
  have e : q * cntN Del X = 2 * (2^k * cntN Del X) := by
    rw [hqd, Nat.pow_succ, Nat.mul_comm (2^k) 2, Nat.mul_assoc]
  omega

/-- **Density one.** S = SD ⊂ {1,2,…} has natural density 1 (for each k, at most X/2^k of 1..X are missing
    once X is large), and N₀ ∪ (−S) has a listing of type ω without monotone 4AP. -/
theorem density_one :
    (∀ k, ∃ X0, ∀ X, X0 ≤ X → 2^k * (X - cntN SD X) ≤ X) ∧
    ∃ f : Nat → Int, Lists f (fun x => 0 ≤ x ∨ ∃ s : Nat, SD s ∧ x = -(s:Int)) ∧ No4AP f := by
  refine ⟨fun k => ?_, VS_listing⟩
  obtain ⟨X0, h⟩ := del_sparse k
  refine ⟨X0, fun X hX => ?_⟩
  have a := cnt_compl X
  have : X - cntN SD X = cntN Del X := by omega
  rw [this]; exact h X hX

/-- any smaller set of negatives, any set of nonnegatives (as long as V is infinite) -/
theorem density_one_sub (V : Int → Prop) (hV : Infinite V) (h : ∀ x, V x → x < 0 → ∃ s : Nat, SD s ∧ x = -(s:Int)) :
    ∃ f : Nat → Int, Lists f V ∧ No4AP f := by
  refine theoremD V hV (fun N => ?_)
  obtain ⟨n, hn, κ, h1, h2, h3⟩ := hypH_VS N
  exact ⟨n, hn, κ, h1, h2, fun i x hi vx sx => h3 i x hi (Or.inr (h x vx (sg_f.1 sx))) sx⟩

#print axioms theoremD
#print axioms hypH_VS
#print axioms density_one
#print axioms density_one_sub
end NC
