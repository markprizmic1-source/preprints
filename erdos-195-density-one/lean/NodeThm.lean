/-
  Erdős #195, session 28, agent lean-2.  gap-9's Theorem N and Theorem C (countable branch set).
  Core Lean 4.14.0 only (no Mathlib).  Sections 1-3 come from agent lean-1's file.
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

/-! ## A. The coarse closure inside a ball, and tameness -/

theorem cls_cls (k : Nat) (x : Int) : cls k (cls k x) = cls k x := by
  simp [cls, Int.emod_emod]

/-- preference of sign s (true = nonnegative) given by the table p: nonnegatives prefer child p,
    negatives the other one -/
def sp (p : Nat → Int → Bool) (s : Bool) (k : Nat) (r : Int) : Bool := if s then p k r else !(p k r)

/-- working preference of sign s: `sp` on F, E elsewhere -/
noncomputable def pr (F : Nat → Int → Prop) (p : Nat → Int → Bool) (s : Bool) (E : Nat → Int → Bool)
    (k : Nat) (r : Int) : Bool := if F k r then sp p s k r else E k r

/-- Coarse demand closure of {|x| ≤ a} inside the ball {x ≡ c mod 2^k0} (V and signs of x dropped:
    this only makes it larger). -/
inductive R (F : Nat → Int → Prop) (p : Nat → Int → Bool) (s : Bool) (O : Nat → Int → Prop)
    (E : Nat → Int → Bool) (i : Nat) (k0 : Nat) (c : Int) (a : Nat) : Int → Prop
  | seed (x : Int) : cls k0 x = cls k0 c → x.natAbs ≤ a → R F p s O E i k0 c a x
  | step (k : Nat) (y x : Int) : R F p s O E i k0 c a y → k0 ≤ k → (F k (cls k y) ∨ O k (cls k y)) →
      cls k x = cls k y → bit k y ≠ pr F p s E k (cls k y) → bit k x = pr F p s E k (cls k y) →
      x.natAbs ≤ 2 * y.natAbs + i → R F p s O E i k0 c a x

theorem R_ball {F p s O E i k0 c a x} (h : R F p s O E i k0 c a x) : cls k0 x = cls k0 c := by
  induction h with
  | seed _ h _ => exact h
  | step k y x _ hk _ hc _ _ _ ih => exact (cls_mono hk hc).trans ih

theorem R_mono {F p s O E i i' k0 c a a' x} (ha : a ≤ a') (hi : i ≤ i')
    (h : R F p s O E i k0 c a x) : R F p s O E i' k0 c a' x := by
  induction h with
  | seed x h h' => exact R.seed x h (by omega)
  | step k y x _ hk h1 hc h2 h3 h4 ih => exact R.step k y x ih hk h1 hc h2 h3 (by omega)

/-- only p on the nodes inside the ball matters -/
theorem R_congr {F p p' s O E i k0 c a x}
    (hp : ∀ k y, k0 ≤ k → cls k0 y = cls k0 c → p k (cls k y) = p' k (cls k y))
    (h : R F p s O E i k0 c a x) : R F p' s O E i k0 c a x := by
  induction h with
  | seed x h h' => exact R.seed x h h'
  | step k y x hy hk h1 hc h2 h3 h4 ih =>
    have e : pr F p s E k (cls k y) = pr F p' s E k (cls k y) := by
      unfold pr sp; rw [hp k y hk (R_ball hy)]
    exact R.step k y x ih hk h1 hc (by rw [← e]; exact h2) (by rw [← e]; exact h3) h4

/-- `Bd M`: every element of the closure has size ≤ M -/
def Bd (F : Nat → Int → Prop) (p : Nat → Int → Bool) (s : Bool) (O : Nat → Int → Prop)
    (E : Nat → Int → Bool) (i k0 : Nat) (c : Int) (a M : Nat) : Prop := ∀ x, R F p s O E i k0 c a x → x.natAbs ≤ M

/-- Join: `cp` is the child preferred at the top node (if that node is active), `cn` the other. -/
theorem join {F p s O E i k0 c a cn cp Mn Mp a'}
    (hn : cls k0 cn = cls k0 c) (hp : cls k0 cp = cls k0 c) (hb : bit k0 cn = !bit k0 cp)
    (hpr : (F k0 (cls k0 c) ∨ O k0 (cls k0 c)) → pr F p s E k0 (cls k0 c) = bit k0 cp)
    (h1 : Bd F p s O E i (k0+1) cn a Mn) (ha : a ≤ a') (ha' : 2*Mn + i ≤ a')
    (h2 : Bd F p s O E i (k0+1) cp a' Mp) : Bd F p s O E i k0 c a (Mn + Mp) := by
  have key : ∀ x, R F p s O E i k0 c a x →
      R F p s O E i (k0+1) cn a x ∨ R F p s O E i (k0+1) cp a' x := by
    intro x h
    induction h with
    | seed x h h' =>
      by_cases hx : bit k0 x = bit k0 cp
      · exact Or.inr (R.seed x ((cls_succ _ _ _).2 ⟨h.trans hp.symm, hx⟩) (by omega))
      · refine Or.inl (R.seed x ((cls_succ _ _ _).2 ⟨h.trans hn.symm, ?_⟩) h')
        rw [hb]; revert hx; cases bit k0 x <;> cases bit k0 cp <;> simp
    | step k y x hy hk h1' hc h2' h3 h4 ih =>
      by_cases e : k = k0
      · subst e
        have hyb := R_ball hy
        rw [hyb] at h1' h2' h3 hc
        rw [hpr h1'] at h2' h3
        rcases ih with h | h
        · have := h1 y h
          exact Or.inr (R.seed x ((cls_succ _ _ _).2 ⟨hc.trans hp.symm, h3⟩) (by omega))
        · exact absurd ((cls_succ _ _ _).1 (R_ball h)).2 h2'
      · rcases ih with h | h
        · exact Or.inl (R.step k y x h (by omega) h1' hc h2' h3 h4)
        · exact Or.inr (R.step k y x h (by omega) h1' hc h2' h3 h4)
  intro x h
  rcases key x h with h | h
  · have := h1 x h; omega
  · have := h2 x h; omega

/-- children -/
theorem child (k : Nat) (c : Int) (b : Bool) : ∃ c', cls k c' = cls k c ∧ bit k c' = b := by
  by_cases h : bit k c = b
  · exact ⟨c, rfl, h⟩
  · have := step_bit k 0 c (c + (2:Int)^k * (2*0+1)) rfl
    refine ⟨_, this.1, ?_⟩
    rw [this.2]; revert h; cases bit k c <;> cases b <;> simp

/-- p with bound G makes the closure in the ball finite, uniformly in s, O, E -/
def TameW (F : Nat → Int → Prop) (k0 : Nat) (c : Int) (p : Nat → Int → Bool) (G : Nat → Nat) : Prop :=
  ∀ s O E i a, i ≤ a → (∀ k r, O k r → k < i) → Bd F p s O E i k0 c a (G a)

def Tame (F : Nat → Int → Prop) (k0 : Nat) (c : Int) : Prop := ∃ p G, TameW F k0 c p G

theorem Bd_congr {F p p' s O E i k0 c a M}
    (hp : ∀ k y, k0 ≤ k → cls k0 y = cls k0 c → p k (cls k y) = p' k (cls k y))
    (h : Bd F p' s O E i k0 c a M) : Bd F p s O E i k0 c a M := fun x hx => h x (R_congr hp hx)

theorem Bd_ball {F p s O E i k0 c c' a M} (hc : cls k0 c' = cls k0 c)
    (h : Bd F p s O E i k0 c a M) : Bd F p s O E i k0 c' a M := by
  intro x hx
  apply h
  induction hx with
  | seed x h h' => exact R.seed x (h.trans hc) h'
  | step k y x _ hk h1 hc h2 h3 h4 ih => exact R.step k y x ih hk h1 hc h2 h3 h4

theorem tame_ball {F k0 c c'} (hc : cls k0 c' = cls k0 c) (h : Tame F k0 c) : Tame F k0 c' := by
  obtain ⟨p, G, h⟩ := h
  exact ⟨p, G, fun s O E i a h1 h2 => Bd_ball hc (h s O E i a h1 h2)⟩

/-- both children tame ⇒ tame -/
theorem tame_join {F k0 c c0 c1} (h0 : cls k0 c0 = cls k0 c) (h1 : cls k0 c1 = cls k0 c)
    (hb : bit k0 c0 = !bit k0 c1) (t0 : Tame F (k0+1) c0) (t1 : Tame F (k0+1) c1) : Tame F k0 c := by
  obtain ⟨p0, G0, t0⟩ := t0
  obtain ⟨p1, G1, t1⟩ := t1
  let p : Nat → Int → Bool := fun k r => if cls (k0+1) r = cls (k0+1) c0 then p0 k r else p1 k r
  have hne : cls (k0+1) c1 ≠ cls (k0+1) c0 := by
    intro e; have := ((cls_succ _ _ _).1 e).2; rw [hb] at this
    revert this; cases bit k0 c1 <;> simp
  have e0 : ∀ k y, k0+1 ≤ k → cls (k0+1) y = cls (k0+1) c0 → p k (cls k y) = p0 k (cls k y) := by
    intro k y hk hy
    have : cls (k0+1) (cls k y) = cls (k0+1) c0 := (cls_mono hk (cls_cls k y)).trans hy
    simp only [p, if_pos this]
  have e1 : ∀ k y, k0+1 ≤ k → cls (k0+1) y = cls (k0+1) c1 → p k (cls k y) = p1 k (cls k y) := by
    intro k y hk hy
    have : cls (k0+1) (cls k y) ≠ cls (k0+1) c0 := by
      rw [(cls_mono hk (cls_cls k y)).trans hy]; exact hne
    simp only [p, if_neg this]
  refine ⟨p, fun a => (G0 a + G1 (2 * G0 a + a)) + (G1 a + G0 (2 * G1 a + a)), ?_⟩
  intro s O E i a hi hO x hx
  by_cases hq : pr F p s E k0 (cls k0 c) = bit k0 c1
  · have := join h0 h1 hb (fun _ => hq) (Bd_congr e0 (t0 s O E i a hi hO)) (a' := 2 * G0 a + a)
      (by omega) (by omega) (Bd_congr e1 (t1 s O E i _ (by omega) hO)) x hx
    simp only; omega
  · have hq' : pr F p s E k0 (cls k0 c) = bit k0 c0 := by
      rw [hb]; revert hq; cases pr F p s E k0 (cls k0 c) <;> cases bit k0 c1 <;> simp
    have := join h1 h0 (by rw [hb]; simp) (fun _ => hq') (Bd_congr e1 (t1 s O E i a hi hO)) (a' := 2 * G1 a + a)
      (by omega) (by omega) (Bd_congr e0 (t0 s O E i _ (by omega) hO)) x hx
    simp only; omega

/-! ## B. One branch point (gap-9 §8, case 2) -/

def asq (G : Nat → Nat → Nat) (I : Nat) : Nat → Nat
  | 0 => I
  | n+1 => 2 * G n (asq G I n) + 2 * asq G I n

theorem asq_mono (G I) {n m : Nat} (h : n ≤ m) : asq G I n ≤ asq G I m := by
  induction h with
  | refl => exact Nat.le_refl _
  | @step m _ ih => simp only [asq]; omega

theorem tame_chain {F : Nat → Int → Prop} {k0 : Nat} (u v : Nat → Int)
    (hu : ∀ n, cls (k0+n) (u (n+1)) = cls (k0+n) (u n))
    (hv1 : ∀ n, cls (k0+n) (v n) = cls (k0+n) (u n))
    (hv2 : ∀ n, bit (k0+n) (v n) = !bit (k0+n) (u (n+1)))
    (ht : ∀ n, Tame F (k0+n+1) (v n)) : Tame F k0 (u 0) := by
  have cu : ∀ n m, n ≤ m → cls (k0+n) (u m) = cls (k0+n) (u n) := by
    intro n m h
    induction h with
    | refl => rfl
    | @step m h ih =>
      have h : n ≤ m := h
      exact (cls_mono (show k0+n ≤ k0+m by omega) (hu m)).trans ih
  have dis : ∀ n y, cls (k0+n+1) y = cls (k0+n+1) (v n) → cls (k0+n+1) y = cls (k0+n+1) (u (n+1)) →
      False := by
    intro n y h1 h2
    have a := ((cls_succ _ _ _).1 h1).2
    have b := ((cls_succ _ _ _).1 h2).2
    have := hv2 n
    rw [← a, ← b] at this
    revert this; cases bit (k0+n) y <;> simp
  obtain ⟨pc, hpc⟩ := Classical.axiomOfChoice ht
  obtain ⟨Gc, hG⟩ := Classical.axiomOfChoice hpc
  -- separation of small integers from the branch
  have sepL : ∀ (l : List Int) (T : Nat), ∃ T', T < T' ∧ ∀ x, x ∈ l →
      cls (k0+T') x = cls (k0+T') (u T') → ∀ n, cls (k0+n) x = cls (k0+n) (u n) := by
    intro l T
    induction l with
    | nil => exact ⟨T+1, by omega, fun x h => by cases h⟩
    | cons z l ih =>
      obtain ⟨T', h1, h2⟩ := ih
      have down : ∀ n m x, n ≤ m → cls (k0+m) x = cls (k0+m) (u m) → cls (k0+n) x = cls (k0+n) (u n) :=
        fun n m x h e => (cls_mono (by omega) e).trans (cu n m h)
      by_cases hz : ∀ n, cls (k0+n) z = cls (k0+n) (u n)
      · refine ⟨T', h1, fun x hx e => ?_⟩
        cases hx with
        | head => exact hz
        | tail _ hx => exact h2 x hx e
      · obtain ⟨m, hm⟩ := Classical.not_forall.1 hz
        refine ⟨T'+m, by omega, fun x hx e => ?_⟩
        cases hx with
        | head => exact absurd (down m _ _ (by omega) e) hm
        | tail _ hx => exact h2 x hx (down T' _ _ (by omega) e)
  have sep : ∀ (IT : Nat × Nat), ∃ T', IT.2 < T' ∧ ∀ x : Int, x.natAbs ≤ 3 * asq Gc IT.1 IT.2 →
      cls (k0+T') x = cls (k0+T') (u T') → ∀ n, cls (k0+n) x = cls (k0+n) (u n) := by
    intro ⟨I, T⟩
    obtain ⟨T', h1, h2⟩ := sepL (box (3 * asq Gc I T)) T
    exact ⟨T', h1, fun x hx => h2 x (mem_box _ _ hx)⟩
  obtain ⟨g, hg⟩ := Classical.axiomOfChoice sep
  let t : Nat → Nat := fun n => Nat.rec 0 (fun I T => g (I, T)) n
  have ts : ∀ I, t I < t (I+1) ∧ ∀ x : Int, x.natAbs ≤ 3 * asq Gc I (t I) →
      cls (k0+t (I+1)) x = cls (k0+t (I+1)) (u (t (I+1))) → ∀ n, cls (k0+n) x = cls (k0+n) (u n) :=
    fun I => hg (I, t I)
  have tm : ∀ I J, I ≤ J → t I ≤ t J := by
    intro I J h
    induction h with
    | refl => exact Nat.le_refl _
    | @step m _ ih => exact Nat.le_trans ih (Nat.le_of_lt (ts m).1)
  have tge : ∀ I, I ≤ t I := by
    intro I
    induction I with
    | zero => exact Nat.zero_le _
    | succ I ih => have := (ts I).1; omega
  let q : Nat → Bool := fun n => decide (∃ I, I % 2 = 0 ∧ t I ≤ n ∧ n < t (I+1))
  have hq : ∀ I n, t I ≤ n → n < t (I+1) → q n = decide (I % 2 = 0) := by
    intro I n h1 h2
    have : (∃ I, I % 2 = 0 ∧ t I ≤ n ∧ n < t (I+1)) ↔ I % 2 = 0 := by
      constructor
      · intro ⟨J, j0, j1, j2⟩
        rcases Nat.lt_trichotomy I J with h | h | h
        · have := tm (I+1) J h; omega
        · rw [h]; exact j0
        · have := tm (J+1) I h; omega
      · intro h; exact ⟨I, h, h1, h2⟩
    show decide _ = _
    exact decide_eq_decide.2 this
  let p : Nat → Int → Bool := fun k r =>
    if ∃ n, k = k0+n ∧ r = cls k (u n) then
      (if q (k-k0) = true then bit k (u (k-k0+1)) else !bit k (u (k-k0+1)))
    else if h : ∃ n, k0+n+1 ≤ k ∧ cls (k0+n+1) r = cls (k0+n+1) (v n) then pc (Classical.choose h) k r
    else true
  have pch : ∀ n, p (k0+n) (cls (k0+n) (u n)) =
      if q n = true then bit (k0+n) (u (n+1)) else !bit (k0+n) (u (n+1)) := by
    intro n
    have h : ∃ m, k0+n = k0+m ∧ cls (k0+n) (u n) = cls (k0+n) (u m) := ⟨n, rfl, rfl⟩
    have e : k0+n-k0 = n := by omega
    simp only [p, if_pos h, e]
  have psd : ∀ n k y, k0+n+1 ≤ k → cls (k0+n+1) y = cls (k0+n+1) (v n) →
      p k (cls k y) = pc n k (cls k y) := by
    intro n k y hk hy
    have h1 : ¬ ∃ m, k = k0+m ∧ cls k y = cls k (u m) := by
      intro ⟨m, e1, e2⟩
      subst e1
      exact dis n y hy ((cls_mono hk e2).trans (cu (n+1) m (by omega)))
    have hy' : cls (k0+n+1) (cls k y) = cls (k0+n+1) (v n) := (cls_mono hk (cls_cls k y)).trans hy
    have h2 : ∃ m, k0+m+1 ≤ k ∧ cls (k0+m+1) (cls k y) = cls (k0+m+1) (v m) := ⟨n, hk, hy'⟩
    simp only [p, if_neg h1, dif_pos h2]
    have hc := (Classical.choose_spec h2).2
    generalize Classical.choose h2 = m at hc
    have : m = n := by
      have aux : ∀ a b z, a < b → cls (k0+a+1) z = cls (k0+a+1) (v a) →
          cls (k0+b+1) z = cls (k0+b+1) (v b) → False := by
        intro a b z hab ha hb
        have := ((cls_succ _ _ _).1 hb).1.trans (hv1 b)
        exact dis a z ha ((cls_mono (show k0+a+1 ≤ k0+b by omega) this).trans (cu (a+1) b (by omega)))
      rcases Nat.lt_trichotomy m n with h | h | h
      · exact (aux _ _ _ h hc hy').elim
      · exact h
      · exact (aux _ _ _ h hy' hc).elim
    rw [this]
  have side : ∀ n s O E i a, i ≤ a → (∀ k r, O k r → k < i) →
      Bd F p s O E i (k0+n+1) (v n) a (Gc n a) :=
    fun n s O E i a h1 h2 => Bd_congr (psd n) (hG n s O E i a h1 h2)
  have main : ∀ (s : Bool) (a : Nat), ∃ M, ∀ O E i, i ≤ a → (∀ k r, O k r → k < i) →
      Bd F p s O E i k0 (u 0) a M := by
    intro s a
    obtain ⟨I, hI, hpar⟩ : ∃ I, a ≤ I ∧ decide (I % 2 = 0) = !s := by
      cases s with
      | true =>
        by_cases h : a % 2 = 0
        · exact ⟨a+1, by omega, by simp; omega⟩
        · exact ⟨a, by omega, by simp; omega⟩
      | false =>
        by_cases h : a % 2 = 0
        · exact ⟨a, by omega, by simp; omega⟩
        · exact ⟨a+1, by omega, by simp; omega⟩
    have hBI : ∀ n, I ≤ asq Gc I n := fun n => asq_mono Gc I (Nat.zero_le n)
    -- s leaves on the whole block
    have leave : ∀ n E, t I ≤ n → n < t (I+1) → F (k0+n) (cls (k0+n) (u n)) →
        pr F p s E (k0+n) (cls (k0+n) (u n)) = bit (k0+n) (v n) := by
      intro n E h1 h2 hF
      have := hq I n h1 h2
      rw [hpar] at this
      rw [pr, if_pos hF, sp, pch, this, hv2]
      cases s <;> simp
    have L1 : ∀ d, ∃ M, ∀ O E i, i ≤ I → (∀ k r, O k r → k < i) → ∀ n, n + d = t (I+1) → t I ≤ n →
        Bd F p s O E i (k0+n) (u n) (asq Gc I (t I)) M := by
      intro d
      induction d with
      | zero =>
        refine ⟨asq Gc I (t I), ?_⟩
        intro O E i hi hO n hn _ x hx
        have hn : n = t (I+1) := by omega
        subst hn
        have := hBI (t I)
        have key : x.natAbs ≤ asq Gc I (t I) ∧ ∀ n, cls (k0+n) x = cls (k0+n) (u n) := by
          induction hx with
          | seed x h h' => exact ⟨h', (ts I).2 x (by omega) h⟩
          | step k y x hy hk h1 hc h2 h3 h4 ih =>
            exfalso
            have hxb := (cls_mono hk hc).trans (R_ball hy)
            have hx' := (ts I).2 x (by omega) hxb
            obtain ⟨m, rfl⟩ : ∃ m, k = k0+m := ⟨k-k0, by omega⟩
            have := (cls_succ (k0+m) x y).1 ((hx' (m+1)).trans (ih.2 (m+1)).symm)
            rw [← this.2, h3] at h2; exact h2 rfl
        exact key.1
      | succ d ih =>
        obtain ⟨M, ih⟩ := ih
        refine ⟨M + Gc (t (I+1) - (d+1)) (2 * M + asq Gc I (t I)), ?_⟩
        intro O E i hi hO n hn hT
        have e : t (I+1) - (d+1) = n := by omega
        rw [e]
        have := hBI (t I); have := tge I
        refine join (cn := u (n+1)) (cp := v n) (hu n) (hv1 n) (by rw [hv2]; simp) ?_
          (ih O E i hi hO (n+1) (by omega) (by omega)) (a' := 2 * M + asq Gc I (t I)) (by omega) (by omega)
          (side n s O E i _ (by omega) hO)
        intro ho
        rcases ho with ho | ho
        · exact leave n E hT (by omega) ho
        · have := hO _ _ ho; omega
    have L2 : ∀ d, ∃ M, ∀ O E i, i ≤ I → (∀ k r, O k r → k < i) → ∀ n, n + d = t I →
        Bd F p s O E i (k0+n) (u n) (asq Gc I n) M := by
      intro d
      induction d with
      | zero =>
        obtain ⟨M, h⟩ := L1 (t (I+1) - t I)
        refine ⟨M, fun O E i hi hO n hn => ?_⟩
        have hn : n = t I := by omega
        subst hn
        exact h O E i hi hO _ (by have := (ts I).1; omega) (Nat.le_refl _)
      | succ d ih =>
        obtain ⟨M, ih⟩ := ih
        refine ⟨M + (Gc (t I - (d+1)) (asq Gc I (t I - (d+1))) +
          Gc (t I - (d+1)) (2 * M + asq Gc I (t I - (d+1)))), ?_⟩
        intro O E i hi hO n hn
        have e : t I - (d+1) = n := by omega
        rw [e]
        have hB := hBI n
        have ih' := ih O E i hi hO (n+1) (by omega)
        have hs : asq Gc I (n+1) = 2 * Gc n (asq Gc I n) + 2 * asq Gc I n := rfl
        by_cases hp : pr F p s E (k0+n) (cls (k0+n) (u n)) = bit (k0+n) (v n)
        · intro x hx
          have := join (cn := u (n+1)) (cp := v n) (hu n) (hv1 n) (by rw [hv2]; simp) (fun _ => hp)
            (fun x hx => ih' x (R_mono (by omega) (Nat.le_refl _) hx)) (a' := 2 * M + asq Gc I n)
            (by omega) (by omega) (side n s O E i _ (by omega) hO) x hx
          omega
        · have hp' : pr F p s E (k0+n) (cls (k0+n) (u n)) = bit (k0+n) (u (n+1)) := by
            have := hv2 n
            revert hp this
            cases pr F p s E (k0+n) (cls (k0+n) (u n)) <;> cases bit (k0+n) (v n) <;>
              cases bit (k0+n) (u (n+1)) <;> simp
          intro x hx
          have := join (cn := v n) (cp := u (n+1)) (hv1 n) (hu n) (hv2 n) (fun _ => hp')
            (side n s O E i _ (by omega) hO) (a' := asq Gc I (n+1)) (by omega) (by omega) ih' x hx
          omega
    obtain ⟨M, h⟩ := L2 (t I)
    refine ⟨M, fun O E i hi hO x hx => ?_⟩
    exact h O E i (by omega) hO 0 (by omega) x (R_mono hI (Nat.le_refl _) hx)
  obtain ⟨M1, h1⟩ := Classical.axiomOfChoice (main true)
  obtain ⟨M2, h2⟩ := Classical.axiomOfChoice (main false)
  refine ⟨p, fun a => M1 a + M2 a, ?_⟩
  intro s O E i a hi hO x hx
  cases s with
  | true => have := h1 a O E i hi hO x hx; simp only; omega
  | false => have := h2 a O E i hi hO x hx; simp only; omega

/-! ## C. Countable branch sets -/

/-- a ball that is not tame contains a node both of whose children are not tame -/
theorem tame_split {F : Nat → Int → Prop} {k0 : Nat} {c : Int} (h : ¬ Tame F k0 c) :
    ∃ k c0 c1, k0 ≤ k ∧ cls k0 c0 = cls k0 c ∧ cls k c0 = cls k c1 ∧ bit k c0 = !bit k c1 ∧
      ¬ Tame F (k+1) c0 ∧ ¬ Tame F (k+1) c1 := by
  apply Classical.byContradiction
  intro hno
  have st : ∀ nc : Nat × Int, ∃ c', ¬ Tame F (k0+nc.1) nc.2 →
      cls (k0+nc.1) c' = cls (k0+nc.1) nc.2 ∧ ¬ Tame F (k0+nc.1+1) c' := by
    intro ⟨n, c⟩
    obtain ⟨c0, a1, a2⟩ := child (k0+n) c false
    obtain ⟨c1, b1, b2⟩ := child (k0+n) c true
    by_cases t0 : Tame F (k0+n+1) c0
    · by_cases t1 : Tame F (k0+n+1) c1
      · exact ⟨c, fun h => absurd (tame_join a1 b1 (by rw [a2, b2]; rfl) t0 t1) h⟩
      · exact ⟨c1, fun _ => ⟨b1, t1⟩⟩
    · exact ⟨c0, fun _ => ⟨a1, t0⟩⟩
  obtain ⟨f, hf⟩ := Classical.axiomOfChoice st
  let u : Nat → Int := fun n => Nat.rec c (fun n c => f (n, c)) n
  have un : ∀ n, ¬ Tame F (k0+n) (u n) := by
    intro n
    induction n with
    | zero => exact h
    | succ n ih => exact (hf (n, u n) ih).2
  have hu : ∀ n, cls (k0+n) (u (n+1)) = cls (k0+n) (u n) := fun n => (hf (n, u n) (un n)).1
  have u0 : ∀ n, cls k0 (u n) = cls k0 c := by
    intro n
    induction n with
    | zero => rfl
    | succ n ih => exact (cls_mono (Nat.le_add_right _ _) (hu n)).trans ih
  obtain ⟨v, hv⟩ := Classical.axiomOfChoice (fun n => child (k0+n) (u n) (!bit (k0+n) (u (n+1))))
  refine h (tame_chain u v hu (fun n => (hv n).1) (fun n => (hv n).2) (fun n => ?_))
  apply Classical.byContradiction
  intro hn
  refine hno ⟨k0+n, u (n+1), v n, Nat.le_add_right _ _, u0 (n+1), (hu n).trans (hv n).1.symm, ?_, un (n+1), hn⟩
  rw [(hv n).2]; simp

/-- w is (a system of representatives of) a 2-adic integer: w k matters mod 2^k only -/
def Branch (w : Nat → Int) : Prop := ∀ k, cls k (w (k+1)) = cls k (w k)

/-- the set of 2-adic integers K is countable -/
def Countable2 (K : (Nat → Int) → Prop) : Prop :=
  ∃ W : Nat → Nat → Int, ∀ w, Branch w → K w → ∃ n, ∀ k, cls k (w k) = cls k (W n k)

/-- first F-level (≥ k0) of z -/
def Top (F : Nat → Int → Prop) (k0 m : Nat) (z : Int) : Prop :=
  k0 ≤ m ∧ F m (cls m z) ∧ ∀ j, k0 ≤ j → j < m → ¬ F j (cls j z)

theorem Top_exists {F : Nat → Int → Prop} {k0 j : Nat} {z : Int} (hj : k0 ≤ j) (h : F j (cls j z)) :
    ∃ m, m ≤ j ∧ Top F k0 m z := by
  obtain ⟨m, ⟨h1, h2⟩, h3, h4⟩ := least_nat (fun m => k0 ≤ m ∧ F m (cls m z)) j ⟨hj, h⟩
  exact ⟨m, h3, h1, h2, fun i hi hlt hF => h4 i hlt ⟨hi, hF⟩⟩

theorem Top_congr {F : Nat → Int → Prop} {k0 m : Nat} {z y : Int} (h : cls m y = cls m z)
    (t : Top F k0 m z) : Top F k0 m y := by
  refine ⟨t.1, by rw [h]; exact t.2.1, fun j h1 h2 => ?_⟩
  rw [cls_mono (by omega) h]; exact t.2.2 j h1 h2

theorem Top_unique {F : Nat → Int → Prop} {k0 m m' : Nat} {z : Int} (t : Top F k0 m z)
    (t' : Top F k0 m' z) : m = m' := by
  rcases Nat.lt_trichotomy m m' with h | h | h
  · exact absurd t.2.1 (t'.2.2 m t.1 h)
  · exact h
  · exact absurd t'.2.1 (t.2.2 m' t'.1 h)

theorem R_seed {F p s O E i k0 c a x} (h : R F p s O E i k0 c a x) :
    ∃ z, cls k0 z = cls k0 c ∧ z.natAbs ≤ a := by
  induction h with
  | seed x h h' => exact ⟨x, h, h'⟩
  | step _ _ _ _ _ _ _ _ _ _ ih => exact ih

def bF (M0 : Nat → Nat) : Nat → Nat → Nat
  | 0, a => a + M0 a
  | n+1, a => M0 a + (bF M0 n a + bF M0 n (2 * bF M0 n a + a))

/-- if all F-nodes inside a ball are tame, the ball is tame -/
theorem tame_F {F : Nat → Int → Prop} {k0 : Nat} {c : Int}
    (ht : ∀ j y, k0 ≤ j → cls k0 y = cls k0 c → F j (cls j y) → Tame F j y) : Tame F k0 c := by
  have ch : ∀ mr : Nat × Int, ∃ pG : (Nat → Int → Bool) × (Nat → Nat),
      Tame F mr.1 mr.2 → TameW F mr.1 mr.2 pG.1 pG.2 := by
    intro mr
    by_cases h : Tame F mr.1 mr.2
    · obtain ⟨p, G, h⟩ := h; exact ⟨(p, G), fun _ => h⟩
    · exact ⟨(fun _ _ => true, fun _ => 0), fun h' => absurd h' h⟩
  obtain ⟨g, hg⟩ := Classical.axiomOfChoice ch
  let p : Nat → Int → Bool := fun k r =>
    if h : ∃ m, m ≤ k ∧ Top F k0 m r then
      (g (Classical.choose h, cls (Classical.choose h) r)).1 k r else true
  have pT : ∀ m z j y, Top F k0 m z → m ≤ j → cls m y = cls m z →
      p j (cls j y) = (g (m, cls m z)).1 j (cls j y) := by
    intro m z j y t hj hy
    have e : cls m (cls j y) = cls m z := (cls_mono hj (cls_cls j y)).trans hy
    have t' := Top_congr e t
    have h : ∃ m, m ≤ j ∧ Top F k0 m (cls j y) := ⟨m, hj, t'⟩
    have hm := Top_unique (Classical.choose_spec h).2 t'
    simp only [p, dif_pos h]
    rw [hm, e]
  have tb : ∀ m z s O E i a, cls k0 z = cls k0 c → Top F k0 m z → i ≤ a → (∀ k r, O k r → k < i) →
      Bd F p s O E i m z a ((g (m, cls m z)).2 a) := by
    intro m z s O E i a hz t hi hO
    have h1 : Tame F m (cls m z) := tame_ball (cls_cls m z) (ht m z t.1 hz t.2.1)
    have h2 := hg (m, cls m z) h1 s O E i a hi hO
    exact Bd_congr (fun j y hj hy => pT m z j y t hj hy) (Bd_ball (cls_cls m z).symm h2)
  have m0 : ∀ a : Nat, ∃ M, ∀ z : Int, z.natAbs ≤ a → ∀ m, Top F k0 m z → (g (m, cls m z)).2 a ≤ M := by
    intro a
    have : ∀ l : List Int, ∃ M, ∀ z, z ∈ l → ∀ m, Top F k0 m z → (g (m, cls m z)).2 a ≤ M := by
      intro l
      induction l with
      | nil => exact ⟨0, fun z h => by cases h⟩
      | cons z l ih =>
        obtain ⟨M, ih⟩ := ih
        by_cases h : ∃ m, Top F k0 m z
        · obtain ⟨m, t⟩ := h
          refine ⟨M + (g (m, cls m z)).2 a, fun x hx m' t' => ?_⟩
          cases hx with
          | head => rw [Top_unique t' t]; omega
          | tail _ hx => have := ih x hx m' t'; omega
        · refine ⟨M, fun x hx m' t' => ?_⟩
          cases hx with
          | head => exact absurd ⟨m', t'⟩ h
          | tail _ hx => exact ih x hx m' t'
    obtain ⟨M, h⟩ := this (box a)
    exact ⟨M, fun z hz => h z (mem_box _ _ hz)⟩
  obtain ⟨M0, hM0⟩ := Classical.axiomOfChoice m0
  have main : ∀ n k c', k0 ≤ k → cls k0 c' = cls k0 c → (∀ j, k0 ≤ j → j < k → ¬ F j (cls j c')) →
      ∀ s O E i a, i ≤ a → (∀ k r, O k r → k < i) → i ≤ k + n → Bd F p s O E i k c' a (bF M0 n a) := by
    intro n
    induction n with
    | zero =>
      intro k c' hk hc' hno s O E i a hi hO hn x hx
      have key : x.natAbs ≤ a ∨ ∃ m z, z.natAbs ≤ a ∧ cls k z = cls k c' ∧ Top F k0 m z ∧ R F p s O E i m z a x := by
        induction hx with
        | seed x _ h => exact Or.inl h
        | step j y x hy hj h1 hc h2 h3 h4 ih =>
          have hF : F j (cls j y) := by
            rcases h1 with h | h
            · exact h
            · have := hO _ _ h; omega
          rcases ih with ih | ⟨m, z, z1, z2, z3, z4⟩
          · obtain ⟨m, hm, t⟩ := Top_exists (Nat.le_trans hk hj) hF
            exact Or.inr ⟨m, y, ih, R_ball hy, t, R.step j y x (R.seed y rfl ih) hm h1 hc h2 h3 h4⟩
          · have hm : m ≤ j := by
              apply Classical.byContradiction; intro hlt
              apply z3.2.2 j (Nat.le_trans hk hj) (by omega)
              rw [← cls_mono (show j ≤ m by omega) (R_ball z4)]; exact hF
            exact Or.inr ⟨m, z, z1, z2, z3, R.step j y x z4 hm h1 hc h2 h3 h4⟩
      simp only [bF]
      rcases key with h | ⟨m, z, z1, z2, z3, z4⟩
      · omega
      · have h1 := tb m z s O E i a ((cls_mono hk z2).trans hc') z3 hi hO x z4
        have h2 := hM0 a z z1 m z3
        omega
    | succ n ih =>
      intro k c' hk hc' hno s O E i a hi hO hn
      by_cases hF : F k (cls k c')
      · intro x hx
        have t : Top F k0 k c' := ⟨hk, hF, hno⟩
        obtain ⟨z, z1, z2⟩ := R_seed hx
        have h1 := tb k c' s O E i a hc' t hi hO x hx
        have h2 := hM0 a z z2 k (Top_congr z1 t)
        rw [z1] at h2
        simp only [bF]; omega
      · obtain ⟨cp, p1, p2⟩ := child k c' (pr F p s E k (cls k c'))
        obtain ⟨cn, n1, n2⟩ := child k c' (!(pr F p s E k (cls k c')))
        have sub : ∀ c'', cls k c'' = cls k c' → ∀ j, k0 ≤ j → j < k+1 → ¬ F j (cls j c'') := by
          intro c'' h j h1 h2
          rw [cls_mono (show j ≤ k by omega) h]
          by_cases e : j = k
          · rw [e]; exact hF
          · exact hno j h1 (by omega)
        intro x hx
        have := join n1 p1 (by rw [n2, p2]) (fun _ => p2.symm)
          (ih (k+1) cn (by omega) ((cls_mono hk n1).trans hc') (sub _ n1) s O E i a hi hO (by omega))
          (a' := 2 * bF M0 n a + a) (by omega) (by omega)
          (ih (k+1) cp (by omega) ((cls_mono hk p1).trans hc') (sub _ p1) s O E i _ (by omega) hO (by omega)) x hx
        simp only [bF]; omega
  exact ⟨p, fun a => bF M0 a a, fun s O E i a hi hO =>
    main a k0 c (Nat.le_refl _) rfl (fun j h1 h2 => by omega) s O E i a hi hO (by omega)⟩

/-- w lies in infinitely many nodes of F -/
def Inf (F : Nat → Int → Prop) (w : Nat → Int) : Prop := ∀ k, ∃ j, k ≤ j ∧ F j (cls j (w j))

theorem tame_countable {F : Nat → Int → Prop} (hK : Countable2 (Inf F)) : Tame F 0 0 := by
  apply Classical.byContradiction
  intro h0
  obtain ⟨W, hW⟩ := hK
  have st : ∀ s : Nat × Nat × Int, ∃ s' : Nat × Int, ¬ Tame F s.2.1 s.2.2 →
      s.2.1 < s'.1 ∧ cls s.2.1 s'.2 = cls s.2.1 s.2.2 ∧ ¬ Tame F s'.1 s'.2 ∧
      F s'.1 (cls s'.1 s'.2) ∧ ∃ l, l ≤ s'.1 ∧ cls l s'.2 ≠ cls l (W s.1 l) := by
    intro ⟨n, k, c⟩
    by_cases h : Tame F k c
    · exact ⟨(0, 0), fun h' => absurd h h'⟩
    · have a1 : ∃ j c', k < j ∧ cls k c' = cls k c ∧ ¬ Tame F j c' ∧ cls j c' ≠ cls j (W n j) := by
        obtain ⟨j, c0, c1, h1, h2, h3, h4, h5, h6⟩ := tame_split h
        by_cases e : cls (j+1) c0 = cls (j+1) (W n (j+1))
        · refine ⟨j+1, c1, by omega, (cls_mono h1 h3).symm.trans h2, h6, fun e' => ?_⟩
          have := ((cls_succ _ _ _).1 (e.trans e'.symm)).2
          rw [h4] at this; revert this; cases bit j c1 <;> simp
        · exact ⟨j+1, c0, by omega, h2, h5, e⟩
      obtain ⟨j, c', b1, b2, b3, b4⟩ := a1
      have a2 : ∃ m y, j ≤ m ∧ cls j y = cls j c' ∧ F m (cls m y) ∧ ¬ Tame F m y := by
        apply Classical.byContradiction; intro hn
        refine b3 (tame_F (fun m y h1 h2 h3 => ?_))
        apply Classical.byContradiction; intro h4
        exact hn ⟨m, y, h1, h2, h3, h4⟩
      obtain ⟨m, y, d1, d2, d3, d4⟩ := a2
      exact ⟨(m, y), fun _ => ⟨Nat.lt_of_lt_of_le b1 d1, (cls_mono (Nat.le_of_lt b1) d2).trans b2, d4, d3,
        j, d1, by simp only; rw [d2]; exact b4⟩⟩
  obtain ⟨f, hf⟩ := Classical.axiomOfChoice st
  let z : Nat → Nat × Int := fun n => Nat.rec (0, 0) (fun n c => f (n, c)) n
  have zn : ∀ n, ¬ Tame F (z n).1 (z n).2 := by
    intro n
    induction n with
    | zero => exact h0
    | succ n ih => exact (hf (n, z n) ih).2.2.1
  have zs := fun n => hf (n, z n) (zn n)
  have zk : ∀ n, n ≤ (z n).1 := by
    intro n
    induction n with
    | zero => exact Nat.zero_le _
    | succ n ih => exact Nat.lt_of_le_of_lt ih (zs n).1
  have zmk : ∀ n m, n ≤ m → (z n).1 ≤ (z m).1 := by
    intro n m h
    induction h with
    | refl => exact Nat.le_refl _
    | @step m _ ih => exact Nat.le_trans ih (Nat.le_of_lt (zs m).1)
  have zc : ∀ n m, n ≤ m → cls (z n).1 (z m).2 = cls (z n).1 (z n).2 := by
    intro n m h
    induction h with
    | refl => rfl
    | @step m h ih => exact (cls_mono (zmk n m h) (zs m).2.1).trans ih
  let w : Nat → Int := fun k => (z k).2
  have wb : Branch w := fun k => cls_mono (zk k) (zc k (k+1) (Nat.le_succ k))
  have wz : ∀ n l, l ≤ (z n).1 → cls l (w l) = cls l (z n).2 := by
    intro n l hl
    rcases Nat.le_total n l with h | h
    · exact cls_mono hl (zc n l h)
    · exact (cls_mono (zk l) (zc l n h)).symm
  have ha : Inf F w := by
    intro k
    refine ⟨(z (k+1)).1, Nat.le_trans (Nat.le_succ k) (zk (k+1)), ?_⟩
    rw [wz (k+1) _ (Nat.le_refl _)]; exact (zs k).2.2.2.1
  obtain ⟨n, hn⟩ := hW w wb ha
  obtain ⟨l, hl, hne⟩ := (zs n).2.2.2.2
  exact hne ((wz (n+1) l hl).symm.trans (hn l))
/-! ## D. Theorem N -/

/-- sign; 0 counts as nonnegative -/
def sg (x : Int) : Bool := decide (0 ≤ x)
theorem sg_t {x : Int} : sg x = true ↔ 0 ≤ x := by simp [sg]
theorem sg_f {x : Int} : sg x = false ↔ x < 0 := by simp [sg]; omega

/-- gap-9's demand closure for sign s: rules (s1) and (s2). P: listed elements; O: the other old nodes,
    with preferences E; T: targets. -/
inductive Cl (V : Int → Prop) (F : Nat → Int → Prop) (p : Nat → Int → Bool) (s : Bool)
    (P : Int → Prop) (O : Nat → Int → Prop) (E : Nat → Int → Bool) (T : Int → Prop) : Int → Prop
  | seed (x : Int) : V x → sg x = s → T x → Cl V F p s P O E T x
  | s1 (k : Nat) (y x : Int) : Cl V F p s P O E T y → F k (cls k y) → cls k x = cls k y →
      bit k y ≠ pr F p s E k (cls k y) → bit k x = pr F p s E k (cls k y) → V x → sg x = s →
      2 * x.natAbs ≤ y.natAbs → Cl V F p s P O E T x
  | s2P (k : Nat) (y b : Int) : Cl V F p s P O E T y → (F k (cls k y) ∨ O k (cls k y)) →
      cls k b = cls k y → bit k y ≠ pr F p s E k (cls k y) → bit k b = pr F p s E k (cls k y) →
      P b → V (2*y-b) → sg (2*y-b) = s → Cl V F p s P O E T (2*y-b)
  | s2A (k : Nat) (y b : Int) : Cl V F p s P O E T y → (F k (cls k y) ∨ O k (cls k y)) →
      cls k b = cls k y → bit k y ≠ pr F p s E k (cls k y) → bit k b = pr F p s E k (cls k y) →
      Cl V F p s P O E T b → V (2*y-b) → sg (2*y-b) = s → Cl V F p s P O E T (2*y-b)

theorem Cl_mem {V F p s P O E T x} (h : Cl V F p s P O E T x) : V x ∧ sg x = s := by
  cases h <;> exact ⟨by assumption, by assumption⟩

/-- hypothesis of Theorem N: the closure is finite for all finite data -/
def FinCl (V : Int → Prop) (F : Nat → Int → Prop) (p : Nat → Int → Bool) : Prop :=
  ∀ (s : Bool) (P : Int → Prop) (O : Nat → Int → Prop) (E : Nat → Int → Bool) (T : Int → Prop) (m : Nat),
    (∀ x, P x → x.natAbs ≤ m) → (∀ k r, O k r → k < m) → (∀ x, T x → x.natAbs ≤ m) →
    ∃ L : Nat, ∀ x, Cl V F p s P O E T x → x.natAbs ≤ L

theorem flip_bit {k : Nat} {y b : Int} (hc : cls k b = cls k y) (hb : bit k b ≠ bit k y) :
    cls k (2*y-b) = cls k y ∧ bit k (2*y-b) = bit k b := by
  have hs : split k b y := ⟨hc, by revert hb; cases bit k b <;> cases bit k y <;> simp⟩
  have := (split_ap hs).1
  exact ⟨this.1.symm, by rw [this.2, hs.2]; simp⟩

/-- the coarse closure contains the demand closure -/
theorem finCl_of_tame {V F} (h : Tame F 0 0) : ∃ p, FinCl V F p := by
  obtain ⟨p, G, h⟩ := h
  refine ⟨p, fun s P O E T m hP hO hT => ⟨G m, fun x hx => h s O E m m (Nat.le_refl _) hO x ?_⟩⟩
  induction hx with
  | seed x _ _ h => exact R.seed x (cls_zero _ _) (hT x h)
  | s1 k y x _ h1 hc h2 h3 _ _ h4 ih => exact R.step k y x ih (Nat.zero_le _) (Or.inl h1) hc h2 h3 (by omega)
  | s2P k y b hy h1 hc h2 h3 hb _ _ ih =>
    have := flip_bit hc (by rw [h3]; exact fun e => h2 e.symm)
    have := hP b hb
    exact R.step k y _ ih (Nat.zero_le _) h1 (by simp [*]) h2 (by simp [*]) (by omega)
  | s2A k y b hy h1 hc h2 h3 hb _ hs ih _ =>
    have := flip_bit hc (by rw [h3]; exact fun e => h2 e.symm)
    refine R.step k y _ ih (Nat.zero_le _) h1 (by simp [*]) h2 (by simp [*]) ?_
    have a := (Cl_mem hy).2
    have b := (Cl_mem hb).2
    cases s with
    | true => rw [sg_t] at a b hs; omega
    | false => rw [sg_f] at a b hs; omega

/-- (a, b, 2b−a, 3b−2a) is of type T2: first two terms of one sign, last two of the other
    (0 counted as nonnegative) -/
def IsT2 (a b : Int) : Prop := sg a = sg b ∧ sg (2*b-a) = sg (3*b-2*a) ∧ sg a ≠ sg (2*b-a)

/-- not an exempt progression: if T2, then its node is in F -/
def Ex (F : Nat → Int → Prop) (a b : Int) : Prop := IsT2 a b → ∀ k, split k a b → F k (cls k a)

structure InvN (V : Int → Prop) (F : Nat → Int → Prop) (p : Nat → Int → Bool) (s : Bool)
    (P : Int → Prop) (lt : Int → Int → Prop) (E : Nat → Int → Bool) (M : Nat) : Prop where
  dom : ∀ x y, lt x y → P x ∧ P y
  irr : ∀ x, ¬ lt x x
  trans : ∀ x y z, lt x y → lt y z → lt x z
  total : ∀ x y, P x → P y → x ≠ y → lt x y ∨ lt y x
  sub : ∀ x, P x → V x
  bd : ∀ x, P x → x.natAbs ≤ M
  cov : ∀ a x, P a → sg a = s → V x → sg x = !s → 2 * x.natAbs ≤ a.natAbs → P x
  S1 : ∀ k a x, P a → V x → sg x = sg a → F k (cls k a) → cls k x = cls k a →
    bit k a ≠ sp p (sg a) k (cls k a) → bit k x = sp p (sg a) k (cls k a) →
    2 * x.natAbs ≤ a.natAbs → P x
  I1 : ∀ a b, lt a b → lt b (2*b-a) → V (3*b-2*a) → Ex F a b → lt (3*b-2*a) (2*b-a)
  I2 : ∀ a b k, lt a b → split k a b → V (2*b-a) → V (3*b-2*a) → ¬ P (2*b-a) → ¬ P (3*b-2*a) →
    sg (2*b-a) = sg (3*b-2*a) → Ex F a b → pr F p (sg (2*b-a)) E k (cls k a) = bit k b

def extN (P Q : Int → Prop) (lt lB : Int → Int → Prop) (x y : Int) : Prop :=
  (P x ∧ P y ∧ lt x y) ∨ (P x ∧ ¬ P y ∧ Q y) ∨ (¬ P x ∧ ¬ P y ∧ Q x ∧ Q y ∧ lB x y)

/-- block order: at the first differing digit the e-child comes first -/
noncomputable def ltE (e : Nat → Int → Bool) : Int → Int → Prop := lex (dig e (fun _ _ => False))
theorem ltE_pref {e k x y} (hs : split k x y) (h : ltE e x y) : bit k x = e k (cls k x) := by
  rcases dig_lt compat_false hs h with h | h
  · exact h.2.elim
  · exact h.1
theorem ltE_of {e k x y} (hs : split k x y) (h : bit k x = e k (cls k x)) : ltE e x y :=
  (ord_dig compat_false hs h).2 (fun h => h)

theorem spn {e : Nat → Int → Bool} {k x y} (hs : split k x y) (h : bit k x ≠ e k (cls k x)) :
    bit k y = e k (cls k y) := by
  rw [← hs.1, hs.2]; revert h; cases bit k x <;> cases e k (cls k x) <;> simp
theorem snp {e : Nat → Int → Bool} {k x y} (hs : split k x y) (h : bit k x = e k (cls k x)) :
    bit k y ≠ e k (cls k y) := by
  rw [← hs.1, hs.2]; revert h; cases bit k x <;> cases e k (cls k x) <;> simp

theorem stepN {V F p s P lt E M} (hfin : FinCl V F p) (I : InvN V F p s P lt E M) :
    ∃ P' lt' E' M', InvN V F p (!s) P' lt' E' M' ∧ M + 1 ≤ M' ∧
      (∀ x, V x → sg x = s → x.natAbs ≤ M+1 → P' x) ∧
      (∀ x, P x → P' x) ∧ (∀ x y, lt x y → lt' x y) ∧ (∀ x y, lt' x y → P y → lt x y) := by
  obtain ⟨D, hD⟩ := old_bounded (P := P) (M := M) (K := M)
    (fun x hx => by have := I.bd x hx; constructor <;> omega)
  obtain ⟨L, hL⟩ := hfin s P (old P) (pe P E) (fun x => x.natAbs ≤ M+1) (M+1+D)
    (fun x hx => by have := I.bd x hx; omega) (fun k r h => by have := hD k r h; omega)
    (fun x hx => by omega)
  let A : Int → Prop := Cl V F p s P (old P) (pe P E) (fun x => x.natAbs ≤ M+1)
  let e : Nat → Int → Bool := pr F p s (pe P E)
  let Q : Int → Prop := fun x => P x ∨ A x
  let lt' := extN P Q lt (ltE e)
  let E' : Nat → Int → Bool := fun k r => if old P k r then E k r else !(pe P E k r)
  have hA : ∀ x, A x → V x ∧ sg x = s := fun x h => Cl_mem h
  have PQ : ∀ x, P x → Q x := fun x h => Or.inl h
  have QA : ∀ x, Q x → ¬ P x → A x := fun x h h' => h.resolve_left h'
  have QV : ∀ x, Q x → V x := fun x h => h.elim (I.sub x) (fun h => (hA x h).1)
  have tgt : ∀ x, V x → sg x = s → x.natAbs ≤ M+1 → A x := fun x a b c => Cl.seed x a b c
  have eF : ∀ k r, F k r → e k r = sp p s k r := fun k r h => by simp only [e, pr, if_pos h]
  have eN : ∀ k r, ¬ F k r → e k r = pe P E k r := fun k r h => by simp only [e, pr, if_neg h]
  have toP : ∀ x y, lt' x y → P y → P x ∧ lt x y := by
    intro x y h hy
    rcases h with h | h | h
    · exact ⟨h.1, h.2.2⟩
    · exact absurd hy h.2.1
    · exact absurd hy h.2.1
  have toB : ∀ x y, lt' x y → ¬ P x → ¬ P y ∧ ltE e x y := by
    intro x y h hx
    rcases h with h | h | h
    · exact absurd h.1 hx
    · exact absurd h.1 hx
    · exact ⟨h.2.1, h.2.2.2.2⟩
  have dom' : ∀ x y, lt' x y → Q x ∧ Q y := by
    intro x y h
    rcases h with h | h | h
    · exact ⟨PQ _ h.1, PQ _ h.2.1⟩
    · exact ⟨PQ _ h.1, h.2.2⟩
    · exact ⟨h.2.2.1, h.2.2.2.1⟩
  have irr' : ∀ x, ¬ lt' x x := by
    intro x h
    by_cases hx : P x
    · exact I.irr x (toP x x h hx).2
    · exact lex_irr _ x (toB x x h hx).2
  have mkB : ∀ x y, ¬ P x → ¬ P y → Q x → Q y → ltE e x y → lt' x y :=
    fun x y a b c d g => Or.inr (Or.inr ⟨a, b, c, d, g⟩)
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
      · have a := toB _ _ h1 hx
        have b := toB _ _ h2 a.1
        exact mkB _ _ hx hz qx qz (lex_trans _ a.2 b.2)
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
      · rcases dig_total (e := e) compat_false hne with h | h
        · exact Or.inl (mkB _ _ hx hy qx qy h)
        · exact Or.inr (mkB _ _ hy hx qy qx h)
  -- (s2) with the pair (b, c): c non-preferred puts d into A
  have s2 : ∀ k b c, Q b → A c → split k b c → (F k (cls k b) ∨ old P k (cls k b)) →
      bit k b = e k (cls k b) → V (2*c-b) → sg (2*c-b) = s → A (2*c-b) := by
    intro k b c hb hc hs ho hpb hv hsg
    have hpc := snp hs hpb
    rw [hs.1] at ho hpb
    rcases hb with hb | hb
    · exact Cl.s2P k c b hc ho hs.1 hpc hpb hb hv hsg
    · exact Cl.s2A k c b hc ho hs.1 hpc hpb hb hv hsg
  have I1' : ∀ a b, lt' a b → lt' b (2*b-a) → V (3*b-2*a) → Ex F a b → lt' (3*b-2*a) (2*b-a) := by
    intro a b hab hbc hd hex
    have hne : a ≠ b := by intro h; subst h; exact irr' _ hab
    obtain ⟨k, h1, h2, h3⟩ := ap_split hne
    have qa := (dom' _ _ hab).1
    have qb := (dom' _ _ hab).2
    have qc := (dom' _ _ hbc).2
    by_cases hcP : P (2*b-a)
    · have x1 := toP _ _ hbc hcP
      have x2 := toP _ _ hab x1.1
      have h := I.I1 a b x2.2 x1.2 hd hex
      exact Or.inl ⟨(I.dom _ _ h).1, hcP, h⟩
    have hcA := QA _ qc hcP
    have hcs := (hA _ hcA).2
    -- not all of a, b, c lie in the block
    have fact : P a := by
      apply Classical.byContradiction; intro ha
      have x1 := toB _ _ hab ha
      have x2 := toB _ _ hbc x1.1
      exact snp h1 (ltE_pref h1 x1.2) (ltE_pref h2 x2.2)
    by_cases hdP : P (3*b-2*a)
    · exact Or.inr (Or.inl ⟨hdP, hcP, qc⟩)
    by_cases hds : sg (3*b-2*a) = s
    · -- d has the sign of the block
      have fin : (F k (cls k b) ∨ old P k (cls k b)) → bit k b = e k (cls k b) →
          lt' (3*b-2*a) (2*b-a) := by
        intro ho hpb
        have hdA := s2 k b (2*b-a) qb hcA h2 ho hpb
          (by have e : 2*(2*b-a)-b = 3*b-2*a := by omega
              rw [e]; exact hd)
          (by have e : 2*(2*b-a)-b = 3*b-2*a := by omega
              rw [e]; exact hds)
        have e' : 2*(2*b-a)-b = 3*b-2*a := by omega
        rw [e'] at hdA
        exact mkB _ _ hdP hcP (Or.inr hdA) qc
          (ltE_of (split_symm h3) (spn h3 (snp h2 hpb)))
      by_cases hbP : P b
      · have ho : old P k (cls k a) :=
          ⟨a, b, fact, hbP, rfl, h1.1.symm, by rw [h1.2]; cases bit k a <;> simp⟩
        have he := I.I2 a b k (toP _ _ hab hbP).2 h1 (QV _ qc) hd hcP hdP (hcs.trans hds.symm) hex
        rw [hcs, h1.1] at he
        rw [h1.1] at ho
        refine fin (Or.inr ho) ?_
        rw [← he]
        simp only [e, pr, pe_old (P := P) (E := E) ho]
      · have hpb := ltE_pref h2 (toB _ _ hbc hbP).2
        by_cases ho : F k (cls k b) ∨ old P k (cls k b)
        · exact fin ho hpb
        · exfalso
          have hF : ¬ F k (cls k a) := fun h => ho (Or.inl (h1.1 ▸ h))
          have hO : ¬ old P k (cls k a) := fun h => ho (Or.inr (h1.1 ▸ h))
          have := pe_new (E := E) hO fact rfl
          refine snp h1 (e := e) ?_ hpb
          rw [eN _ _ hF, this]
    · -- d has the other sign: it was a target at the previous stage
      exfalso
      apply hdP
      have : sg a = s ∧ sg (3*b-2*a) = !s ∧ 2 * (3*b-2*a).natAbs ≤ a.natAbs := by
        cases s with
        | true =>
          have hds : sg (3*b-2*a) = false := by revert hds; cases sg (3*b-2*a) <;> simp
          refine ⟨?_, hds, ?_⟩ <;> rw [sg_t] at * <;> rw [sg_f] at hds <;> omega
        | false =>
          have hds : sg (3*b-2*a) = true := by revert hds; cases sg (3*b-2*a) <;> simp
          refine ⟨?_, hds, ?_⟩ <;> rw [sg_f] at * <;> rw [sg_t] at hds <;> omega
      exact I.cov a _ fact this.1 hd this.2.1 this.2.2
  have I2' : ∀ a b k, lt' a b → split k a b → V (2*b-a) → V (3*b-2*a) → ¬ Q (2*b-a) → ¬ Q (3*b-2*a) →
      sg (2*b-a) = sg (3*b-2*a) → Ex F a b → pr F p (sg (2*b-a)) E' k (cls k a) = bit k b := by
    intro a b k hab h1 hc hd hcQ hdQ hcd hex
    obtain ⟨h2, h3⟩ := split_ap h1
    have qa := (dom' _ _ hab).1
    have qb := (dom' _ _ hab).2
    by_cases hbP : P b
    · have x1 := toP _ _ hab hbP
      have ho : old P k (cls k a) :=
        ⟨a, b, x1.1, hbP, rfl, h1.1.symm, by rw [h1.2]; cases bit k a <;> simp⟩
      rw [← I.I2 a b k x1.2 h1 hc hd (fun h => hcQ (PQ _ h)) (fun h => hdQ (PQ _ h)) hcd hex]
      simp only [pr, E', if_pos ho]
    have hbA := QA _ qb hbP
    have hbs := (hA _ hbA).2
    by_cases hcs : sg (2*b-a) = s
    · -- c, d have the sign of the block
      by_cases ho : F k (cls k a) ∨ old P k (cls k a)
      · have e1 : pr F p (sg (2*b-a)) E' k (cls k a) = e k (cls k a) := by
          rw [hcs]
          by_cases hF : F k (cls k a)
          · simp only [e, pr, if_pos hF]
          · have ho := ho.resolve_left hF
            simp only [e, pr, if_neg hF, E', if_pos ho, pe_old (P := P) (E := E) ho]
        rw [e1]
        apply Classical.byContradiction; intro hne
        have hpa : bit k a = e k (cls k a) := by
          have := h1.2
          revert hne this
          cases e k (cls k a) <;> cases bit k a <;> cases bit k b <;> simp
        exact hcQ (Or.inr (s2 k a b qa hbA h1 ho hpa hc hcs))
      · have hF : ¬ F k (cls k a) := fun h => ho (Or.inl h)
        have hO : ¬ old P k (cls k a) := fun h => ho (Or.inr h)
        have : pe P E k (cls k a) = bit k a := by
          by_cases haP : P a
          · exact pe_new hO haP rfl
          · have := ltE_pref h1 (toB _ _ hab haP).2
            rw [eN _ _ hF] at this; exact this.symm
        simp only [pr, if_neg hF, E', if_neg hO, this, h1.2]
    · -- c, d have the other sign: a T2 progression, so its node is in F
      have hcs' : sg (2*b-a) = !s := by
        revert hcs; cases sg (2*b-a) <;> cases s <;> simp
      have ha : sg a = s ∧ 2 * b.natAbs ≤ a.natAbs := by
        cases s with
        | true =>
          have hcs' : sg (2*b-a) = false := hcs'
          constructor
          · rw [sg_t] at *; rw [sg_f] at hcs'; omega
          · rw [sg_t] at hbs; rw [sg_f] at hcs'; omega
        | false =>
          have hcs' : sg (2*b-a) = true := hcs'
          constructor
          · rw [sg_f] at *; rw [sg_t] at hcs'; omega
          · rw [sg_f] at hbs; rw [sg_t] at hcs'; omega
      have hF : F k (cls k a) := hex ⟨ha.1.trans hbs.symm, hcd, by rw [ha.1]; exact fun h => hcs h.symm⟩ k h1
      rw [hcs', pr, if_pos hF]
      have hsp : sp p (!s) k (cls k a) = !(sp p s k (cls k a)) := by
        unfold sp; cases s <;> simp
      rw [hsp]
      apply Classical.byContradiction; intro hne
      have hb' : bit k b = sp p s k (cls k a) := by
        revert hne; cases sp p s k (cls k a) <;> cases bit k b <;> simp
      have ha' : bit k a ≠ sp p s k (cls k a) := by
        rw [← hb', h1.2]; cases bit k a <;> simp
      by_cases haP : P a
      · exact hbP (I.S1 k a b haP (QV _ qb) (hbs.trans ha.1.symm) hF h1.1.symm (by rw [ha.1]; exact ha')
          (by rw [ha.1]; exact hb') ha.2)
      · have := ltE_pref h1 (toB _ _ hab haP).2
        rw [eF _ _ hF] at this; exact ha' this
  refine ⟨Q, lt', E', max L (M+1), ⟨dom', irr', trans', total', QV, ?_, ?_, ?_, I1', I2'⟩, by omega,
    fun x a b c => Or.inr (tgt x a b c), PQ, ?_, ?_⟩
  · intro x hx
    rcases hx with h | h
    · have := I.bd x h; omega
    · have := hL x h; omega
  · intro a x ha hsa hx hsx h
    have hsx : sg x = s := by rw [hsx]; simp
    have haP : P a := by
      apply Classical.byContradiction; intro hn
      have := (hA a (QA a ha hn)).2
      rw [this] at hsa; revert hsa; cases s <;> simp
    have := I.bd a haP
    exact Or.inr (tgt x hx hsx (by omega))
  · intro k a x ha hx hsx hF hc h1 h2 h
    by_cases haP : P a
    · exact Or.inl (I.S1 k a x haP hx hsx hF hc h1 h2 h)
    · have haA := QA a ha haP
      have hs := (hA a haA).2
      rw [hs] at h1 h2
      exact Or.inr (Cl.s1 k a x haA hF hc (by rw [pr, if_pos hF]; exact h1) (by rw [pr, if_pos hF]; exact h2)
        hx (hsx.trans hs) h)
  · intro x y h; have := I.dom _ _ h; exact Or.inl ⟨this.1, this.2, h⟩
  · intro x y h hy; exact (toP x y h hy).2

structure StN (V : Int → Prop) (F : Nat → Int → Prop) (p : Nat → Int → Bool) where
  s : Bool
  P : Int → Prop
  lt : Int → Int → Prop
  E : Nat → Int → Bool
  M : Nat
  inv : InvN V F p s P lt E M

theorem startN (V F p) : InvN V F p true (fun _ => False) (fun _ _ => False) (fun _ _ => true) 0 where
  dom := fun _ _ h => h.elim
  irr := fun _ h => h
  trans := fun _ _ _ h => h.elim
  total := fun _ _ h => h.elim
  sub := fun _ h => h.elim
  bd := fun _ h => h.elim
  cov := fun _ _ h => h.elim
  S1 := fun _ _ _ h => h.elim
  I1 := fun _ _ h => h.elim
  I2 := fun _ _ _ h => h.elim

/-- V is infinite (otherwise it has no listing indexed by ℕ) -/
def Infinite (V : Int → Prop) : Prop := ∀ N : Nat, ∃ x, V x ∧ N < x.natAbs

/-- every monotone 4AP of f is a T2 progression (two consecutive terms of each sign, 0 counted as
    nonnegative) whose node is not in F -/
def OnlyT2Off (F : Nat → Int → Prop) (f : Nat → Int) : Prop :=
  ∀ (a d : Int) (i j k l : Nat), d ≠ 0 → i < j → j < k → k < l →
    f i = a → f j = a + d → f k = a + 2*d → f l = a + 3*d →
    ((0 ≤ a ∧ 0 ≤ a+d ∧ a+2*d < 0 ∧ a+3*d < 0) ∨ (a < 0 ∧ a+d < 0 ∧ 0 ≤ a+2*d ∧ 0 ≤ a+3*d)) ∧
    ∃ n, split n a (a+d) ∧ ¬ F n (cls n a)

/-- **Theorem N** (gap-9 §2). -/
theorem theoremN (V : Int → Prop) (F : Nat → Int → Prop) (p : Nat → Int → Bool) (hV : Infinite V)
    (hfin : FinCl V F p) : ∃ f : Nat → Int, Lists f V ∧ OnlyT2Off F f := by
  have hs : ∀ s : StN V F p, ∃ s' : StN V F p, s'.s = !s.s ∧ s.M + 1 ≤ s'.M ∧
      (∀ x, V x → sg x = s.s → x.natAbs ≤ s.M+1 → s'.P x) ∧
      (∀ x, s.P x → s'.P x) ∧ (∀ x y, s.lt x y → s'.lt x y) ∧
      (∀ x y, s'.lt x y → s.P y → s.lt x y) := by
    intro s
    obtain ⟨P, lt, E, M, I, h⟩ := stepN hfin s.inv
    exact ⟨⟨_, P, lt, E, M, I⟩, rfl, h⟩
  obtain ⟨nx, hnx⟩ := Classical.axiomOfChoice hs
  let q : Nat → StN V F p := fun n => Nat.rec ⟨_, _, _, _, _, startN V F p⟩ (fun _ x => nx x) n
  have qs := fun n => hnx (q n)
  have qM : ∀ n : Nat, n ≤ (q n).M := by
    intro n
    induction n with
    | zero => exact Nat.zero_le _
    | succ n ih => exact Nat.le_trans (Nat.succ_le_succ ih) (qs n).2.1
  have mP : ∀ m n, m ≤ n → ∀ x, (q m).P x → (q n).P x := by
    intro m n h
    induction h with
    | refl => exact fun _ h => h
    | @step n _ ih => exact fun x hx => (qs n).2.2.2.1 x (ih x hx)
  have mL : ∀ m n, m ≤ n → ∀ x y, (q m).lt x y → (q n).lt x y := by
    intro m n h
    induction h with
    | refl => exact fun _ _ h => h
    | @step n _ ih => exact fun x y hx => (qs n).2.2.2.2.1 x y (ih x y hx)
  have mI : ∀ m n, m ≤ n → ∀ x y, (q n).lt x y → (q m).P y → (q m).lt x y := by
    intro m n h
    induction h with
    | refl => exact fun _ _ h _ => h
    | @step n hle ih => exact fun x y hx hy => ih x y ((qs n).2.2.2.2.2 x y hx (mP _ _ hle y hy)) hy
  have cov : ∀ x, V x → ∃ n, (q n).P x := by
    intro x hx
    by_cases h : sg x = (q x.natAbs).s
    · exact ⟨x.natAbs+1, (qs x.natAbs).2.2.1 x hx h (by have := qM x.natAbs; omega)⟩
    · refine ⟨x.natAbs+1+1, (qs (x.natAbs+1)).2.2.1 x hx ?_ (by have := qM (x.natAbs+1); omega)⟩
      have e : (q (x.natAbs+1)).s = !(q x.natAbs).s := (qs x.natAbs).1
      rw [e]; revert h; cases sg x <;> cases (q x.natAbs).s <;> simp
  let L : Int → Int → Prop := fun x y => ∃ n, (q n).lt x y
  have Ldom : ∀ x y, L x y → V x ∧ V y := by
    intro x y ⟨n, h⟩; have := (q n).inv.dom _ _ h
    exact ⟨(q n).inv.sub x this.1, (q n).inv.sub y this.2⟩
  have Lirr : ∀ x, ¬ L x x := fun x ⟨n, h⟩ => (q n).inv.irr x h
  have Ltrans : ∀ x y z, L x y → L y z → L x z := by
    intro x y z ⟨m, h1⟩ ⟨n, h2⟩
    exact ⟨m+n, (q _).inv.trans _ _ _ (mL m _ (by omega) _ _ h1) (mL n _ (by omega) _ _ h2)⟩
  have Ltotal : ∀ x y, V x → V y → x ≠ y → L x y ∨ L y x := by
    intro x y hx hy hne
    obtain ⟨m, h1⟩ := cov x hx
    obtain ⟨n, h2⟩ := cov y hy
    rcases (q (m+n)).inv.total x y (mP m _ (by omega) _ h1) (mP n _ (by omega) _ h2) hne with h | h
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
    exact ⟨box (q n).M, fun x hx => mem_box _ _ ((q n).inv.bd x ((q n).inv.dom _ _ (Lini x y n hx hn)).1)⟩
  have Lnomax : ∀ x, V x → ∃ y, L x y := by
    intro x hx
    obtain ⟨n, hn⟩ := cov x hx
    obtain ⟨y, hy, hyM⟩ := hV (q n).M
    have hnP : ¬ (q n).P y := fun h => by have := (q n).inv.bd _ h; omega
    rcases Ltotal x _ hx hy (fun e => hnP (e ▸ hn)) with h | h
    · exact ⟨_, h⟩
    · exact absurd ((q n).inv.dom _ _ (Lini _ _ n h hn)).1 hnP
  obtain ⟨x0, hx0, _⟩ := hV 0
  obtain ⟨f, f1, f2, f3⟩ := enum Ldom Lirr Ltrans Ltotal Lfin ⟨x0, hx0⟩ Lnomax
  refine ⟨f, ⟨?_, fun x => ⟨f2 x, fun ⟨n, h⟩ => h ▸ f1 n⟩⟩, ?_⟩
  · intro i j h
    rcases Nat.lt_trichotomy i j with h' | h' | h'
    · exact absurd (f3 _ _ h') (by rw [h]; exact Lirr _)
    · exact h'
    · exact absurd (f3 _ _ h') (by rw [h]; exact Lirr _)
  · intro a d i j k l _ hij hjk hkl e1 e2 e3 e4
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
    have hex : ¬ Ex F a (a+d) := fun hex =>
      Lirr _ (Ltrans _ _ _ ⟨_, (q (m+n)).inv.I1 _ _ h1 h2 xd hex⟩ l3)
    obtain ⟨hT, hF⟩ := Classical.not_imp.1 hex
    obtain ⟨u, hu⟩ := Classical.not_forall.1 hF
    refine ⟨?_, u, Classical.not_imp.1 hu⟩
    obtain ⟨t1, t2, t3⟩ := hT
    rw [ec, ed]
    cases ha : sg a with
    | true =>
      have hc : sg (2*(a+d)-a) = false := by rw [ha] at t3; revert t3; cases sg (2*(a+d)-a) <;> simp
      rw [ha] at t1; rw [hc] at t2
      exact Or.inl ⟨sg_t.1 ha, sg_t.1 t1.symm, sg_f.1 hc, sg_f.1 t2.symm⟩
    | false =>
      have hc : sg (2*(a+d)-a) = true := by rw [ha] at t3; revert t3; cases sg (2*(a+d)-a) <;> simp
      rw [ha] at t1; rw [hc] at t2
      exact Or.inr ⟨sg_f.1 ha, sg_f.1 t1.symm, sg_t.1 hc, sg_t.1 t2.symm⟩

/-- If every T2 node of V is in F, no monotone 4AP is left. -/
theorem no4AP_of_off {V F f} (h : Lists f V) (hf : OnlyT2Off F f)
    (hF : ∀ a d n, V a → V (a+d) → V (a+2*d) → V (a+3*d) → split n a (a+d) →
      ((0 ≤ a ∧ 0 ≤ a+d ∧ a+2*d < 0 ∧ a+3*d < 0) ∨ (a < 0 ∧ a+d < 0 ∧ 0 ≤ a+2*d ∧ 0 ≤ a+3*d)) →
      F n (cls n a)) : No4AP f := by
  intro a d i j k l hd hij hjk hkl ⟨e1, e2, e3, e4⟩
  obtain ⟨t, n, h1, h2⟩ := hf a d i j k l hd hij hjk hkl e1 e2 e3 e4
  exact h2 (hF a d n ((h.2 _).2 ⟨i, e1⟩) ((h.2 _).2 ⟨j, e2⟩) ((h.2 _).2 ⟨k, e3⟩) ((h.2 _).2 ⟨l, e4⟩) h1 t)

/-! ## E. Theorem C -/

/-- Theorem C2, any infinite V: it suffices that only countably many 2-adic integers
    lie in infinitely many nodes of F. -/
theorem theoremC2 (V : Int → Prop) (F : Nat → Int → Prop) (hV : Infinite V)
    (hK : Countable2 (Inf F)) : ∃ f : Nat → Int, Lists f V ∧ OnlyT2Off F f := by
  obtain ⟨p, hp⟩ := finCl_of_tame (V := V) (tame_countable hK)
  exact theoremN V F p hV hp

/-- w ∈ cl(V₊) ∩ cl(V₋) in ℤ₂ -/
def TwoSided (V : Int → Prop) (w : Nat → Int) : Prop :=
  ∀ k, (∃ x, V x ∧ 0 ≤ x ∧ cls k x = cls k (w k)) ∧ (∃ y, V y ∧ y < 0 ∧ cls k y = cls k (w k))

/-- **Theorem C1** (gap-9 §8): if cl(V₊) ∩ cl(V₋) ⊂ ℤ₂ is countable, V has a listing with no monotone 4AP. -/
theorem theoremC1 (V : Int → Prop) (hV : Infinite V) (hK : Countable2 (TwoSided V)) :
    ∃ f : Nat → Int, Lists f V ∧ No4AP f := by
  let F : Nat → Int → Prop := fun k r =>
    (∃ x, V x ∧ 0 ≤ x ∧ cls k x = r) ∧ (∃ y, V y ∧ y < 0 ∧ cls k y = r)
  have hA : Countable2 (Inf F) := by
    obtain ⟨W, hW⟩ := hK
    refine ⟨W, fun w hw ha => hW w hw (fun k => ?_)⟩
    obtain ⟨j, hj, ⟨x1, v1, s1, c1⟩, ⟨x2, v2, s2, c2⟩⟩ := ha k
    have wk : cls k (w j) = cls k (w k) := by
      clear c1 c2
      induction hj with
      | refl => rfl
      | @step m h ih => exact (cls_mono h (hw m)).trans ih
    exact ⟨⟨x1, v1, s1, (cls_mono hj c1).trans wk⟩, ⟨x2, v2, s2, (cls_mono hj c2).trans wk⟩⟩
  obtain ⟨f, h1, h2⟩ := theoremC2 V F hV hA
  refine ⟨f, h1, no4AP_of_off h1 h2 ?_⟩
  intro a d n va _ vc _ hs ht
  have hc : cls n (a+2*d) = cls n a := by
    have := (split_ap hs).1.1
    have e : 2*(a+d)-a = a+2*d := by omega
    rw [e] at this; exact this.symm.trans hs.1.symm
  rcases ht with t | t
  · exact ⟨⟨a, va, t.1, rfl⟩, ⟨_, vc, t.2.2.1, hc⟩⟩
  · exact ⟨⟨_, vc, t.2.2.1, hc⟩, ⟨a, va, t.1, rfl⟩⟩

/-! ## F. Corollaries -/

/-- N₀ ∪ (−S) has a 4AP-free listing whenever the 2-adic closure of −S is countable. -/
theorem nonneg_union (S : Int → Prop)
    (hK : Countable2 (fun w => ∀ k, ∃ s, S s ∧ cls k (-s) = cls k (w k))) :
    ∃ f : Nat → Int, Lists f (fun x => 0 ≤ x ∨ S (-x)) ∧ No4AP f := by
  refine theoremC1 _ (fun N => ⟨(N:Int)+1, Or.inl (by omega), by omega⟩) ?_
  obtain ⟨W, hW⟩ := hK
  refine ⟨W, fun w hw h => hW w hw (fun k => ?_)⟩
  obtain ⟨y, h1, h2, h3⟩ := (h k).2
  refine ⟨-y, h1.resolve_left (by omega), ?_⟩
  rw [Int.neg_neg]; exact h3

/-- V₀ = {± 2^j (4i+1) : i, j ≥ 0} -/
def V0 (x : Int) : Prop :=
  ∃ i j : Nat, x = (2:Int)^j * (4*(i:Int)+1) ∨ x = -((2:Int)^j * (4*(i:Int)+1))

theorem V0_listing : ∃ f : Nat → Int, Lists f V0 ∧ No4AP f := by
  have posi : ∀ i j : Nat, (0:Int) < (2:Int)^j * (4*(i:Int)+1) := fun i j =>
    Int.mul_pos (two_pow_pos j) (by omega)
  refine theoremC1 V0 ?_ ⟨fun _ _ => 0, ?_⟩
  · intro N
    refine ⟨4*(N:Int)+1, ⟨N, 0, Or.inl (by simp)⟩, by omega⟩
  · intro w hw h
    refine ⟨0, fun k => ?_⟩
    apply Classical.byContradiction
    intro hne
    have wk : cls k (w (k+2)) = cls k (w k) := (cls_mono (Nat.le_succ k) (hw (k+1))).trans (hw k)
    obtain ⟨⟨x, ⟨i, j, hx⟩, sx, cx⟩, ⟨y, ⟨i', j', hy⟩, sy, cy⟩⟩ := h (k+2)
    have hx : x = (2:Int)^j * (4*(i:Int)+1) := by
      rcases hx with h | h
      · exact h
      · have := posi i j; omega
    have hy : y = -((2:Int)^j' * (4*(i':Int)+1)) := by
      rcases hy with h | h
      · have := posi i' j'; omega
      · exact h
    have bx := step_bit j (2*(i:Int)) 0 x (by rw [hx]; have e : 2*(2*(i:Int))+1 = 4*i+1 := by omega
                                              rw [e]; omega)
    have by' := step_bit j' (-(2*(i':Int))-1) 0 y (by
      rw [hy]; have e : 2*(-(2*(i':Int))-1)+1 = -(4*i'+1) := by omega
      rw [e, Int.mul_neg]; omega)
    have cxk := (cls_mono (show k ≤ k+2 by omega) cx).trans wk
    have cyk := (cls_mono (show k ≤ k+2 by omega) cy).trans wk
    have hj : j < k := by
      apply Classical.byContradiction; intro hc
      exact hne (cxk.symm.trans (cls_mono (by omega) bx.1))
    have hj' : j' < k := by
      apply Classical.byContradiction; intro hc
      exact hne (cyk.symm.trans (cls_mono (by omega) by'.1))
    have exy : cls (k+2) x = cls (k+2) y := cx.trans cy.symm
    have key : ∀ j j' x y, j < j' → j' < k → cls (k+2) x = cls (k+2) y →
        bit j x = !bit j 0 → cls j' y = cls j' 0 → False := by
      intro j j' x y h1 h2 h3 h4 h5
      have a := ((cls_succ j _ _).1 (cls_mono (show j+1 ≤ k+2 by omega) h3)).2
      have b := ((cls_succ j _ _).1 (cls_mono (show j+1 ≤ j' by omega) h5)).2
      rw [a, b] at h4; revert h4; cases bit j 0 <;> simp
    have hjj : j = j' := by
      rcases Nat.lt_trichotomy j j' with h | h | h
      · exact (key j j' x y h hj' exy bx.2 by'.1).elim
      · exact h
      · exact (key j' j y x h hj exy.symm by'.2 bx.1).elim
    subst hjj
    have e2 := cls_mono (show j+2 ≤ k+2 by omega) exy
    unfold cls at e2
    have d1 := Int.emod_add_ediv x ((2:Int)^(j+2))
    have d2 := Int.emod_add_ediv y ((2:Int)^(j+2))
    rw [e2] at d1
    have p2 : (2:Int)^(j+2) = (2:Int)^j * 4 := by
      rw [Int.pow_succ, Int.pow_succ, Int.mul_assoc]; rfl
    have : (2:Int)^j * (4*(i:Int)+1 + (4*(i':Int)+1)) =
        (2:Int)^j * (4 * (x / (2:Int)^(j+2) - y / (2:Int)^(j+2))) := by
      rw [← Int.mul_assoc, ← p2, Int.mul_sub, Int.mul_add]
      omega
    have := Int.eq_of_mul_eq_mul_left (by have := two_pow_pos j; omega) this
    omega

/-- V₀ contains the T2 progressions 2^j·(−5, −2, 1, 4), at the node (j, 0), for every j. -/
theorem V0_has_T2 (j : Nat) : V0 (-((2:Int)^j*5)) ∧ V0 (-((2:Int)^j*2)) ∧ V0 ((2:Int)^j) ∧ V0 ((2:Int)^j*4) := by
  have p1 : (2:Int)^(j+1) = (2:Int)^j * 2 := Int.pow_succ _ _
  have p2 : (2:Int)^(j+2) = (2:Int)^j * 4 := by rw [Int.pow_succ, Int.pow_succ, Int.mul_assoc]; rfl
  refine ⟨⟨1, j, Or.inr rfl⟩, ⟨0, j+1, Or.inr ?_⟩, ⟨0, j, Or.inl ?_⟩, ⟨0, j+2, Or.inl ?_⟩⟩
  · rw [p1]; simp
  · simp
  · rw [p2]; simp

/-- Wall theorem: for every countable closed K = {W 0, W 1, …} ⊂ ℤ₂, ℤ has a listing whose only
    monotone 4APs are T2 progressions at nodes (balls) that contain no point of K. -/
theorem wall (W : Nat → Nat → Int) (hW : ∀ n, Branch (W n))
    (closed : ∀ w, Branch w → (∀ k, ∃ n, cls k (w k) = cls k (W n k)) → ∃ n, ∀ k, cls k (w k) = cls k (W n k)) :
    ∃ f : Nat → Int, Lists f (fun _ => True) ∧ OnlyT2Off (fun k r => ∃ n, r = cls k (W n k)) f := by
  refine theoremC2 _ _ (fun N => ⟨(N:Int)+1, trivial, by omega⟩) ⟨W, fun w hw ha => closed w hw (fun k => ?_)⟩
  obtain ⟨j, hj, n, hn⟩ := ha k
  have wk : ∀ v, Branch v → cls k (v j) = cls k (v k) := by
    intro v hv
    clear hn
    induction hj with
    | refl => rfl
    | @step m h ih => exact (cls_mono h (hv m)).trans ih
  exact ⟨n, (wk w hw).symm.trans ((cls_mono hj hn).trans (wk _ (hW n)))⟩

/-- one 2-adic integer w -/
theorem wall_one (w : Nat → Int) (hw : Branch w) :
    ∃ f : Nat → Int, Lists f (fun _ => True) ∧ OnlyT2Off (fun k r => r = cls k (w k)) f := by
  obtain ⟨f, h1, h2⟩ := wall (fun _ => w) (fun _ => hw)
    (fun w' _ h => ⟨0, fun k => (h k).elim fun _ h => h⟩)
  refine ⟨f, h1, fun a d i j k l hd a1 a2 a3 e1 e2 e3 e4 => ?_⟩
  obtain ⟨t, n, s, hn⟩ := h2 a d i j k l hd a1 a2 a3 e1 e2 e3 e4
  exact ⟨t, n, s, fun h => hn ⟨0, h⟩⟩

/-- rank 2: K = {0} ∪ {2^i : i ≥ 0} -/
theorem wall_rank_two : ∃ f : Nat → Int, Lists f (fun _ => True) ∧
    OnlyT2Off (fun k r => r = cls k 0 ∨ ∃ i : Nat, r = cls k ((2:Int)^i)) f := by
  let W : Nat → Nat → Int := fun n _ => match n with | 0 => 0 | i+1 => (2:Int)^i
  have small : ∀ i k : Nat, cls k ((2:Int)^i) ≠ cls k 0 → cls k ((2:Int)^i) = (2:Int)^i := by
    intro i k h
    have hik : i < k := by
      apply Classical.byContradiction; intro hc
      apply h
      obtain ⟨c, hc⟩ := pow_dvd_mono (show k ≤ i by omega)
      rw [hc]; simp [cls]
    have := pow_le_mono (show i+1 ≤ k by omega)
    have h0 := two_pow_pos i
    rw [Int.pow_succ] at this
    exact Int.emod_eq_of_lt (by omega) (by omega)
  obtain ⟨f, h1, h2⟩ := wall W (fun _ _ => rfl) (by
    intro w hw h
    by_cases hz : ∀ k, cls k (w k) = cls k 0
    · exact ⟨0, hz⟩
    · obtain ⟨k0, hk0⟩ := Classical.not_forall.1 hz
      have wm : ∀ k m, k ≤ m → cls k (w m) = cls k (w k) := by
        intro k m h
        induction h with
        | refl => rfl
        | @step m h ih => exact (cls_mono h (hw m)).trans ih
      obtain ⟨n, hn⟩ := h k0
      refine ⟨n, fun k => ?_⟩
      obtain ⟨n', hn'⟩ := h (k0+k)
      have h3 := (wm k0 (k0+k) (by omega)).symm.trans (cls_mono (show k0 ≤ k0+k by omega) hn')
      have h4 := (wm k (k0+k) (by omega)).symm.trans (cls_mono (show k ≤ k0+k by omega) hn')
      rw [h4]
      match n, n', hn, h3 with
      | 0, _, hn, _ => exact absurd hn hk0
      | _+1, 0, _, h3 => exact absurd h3 hk0
      | i+1, i'+1, hn, h3 =>
        have a := small i k0 (fun e => hk0 (hn.trans e))
        have b := small i' k0 (fun e => hk0 (h3.trans e))
        have : (2:Int)^i = (2:Int)^i' := by rw [← a, ← b]; exact hn.symm.trans h3
        show cls k ((2:Int)^i') = cls k ((2:Int)^i)
        rw [this])
  refine ⟨f, h1, fun a d i j k l hd a1 a2 a3 e1 e2 e3 e4 => ?_⟩
  obtain ⟨t, n, s, hn⟩ := h2 a d i j k l hd a1 a2 a3 e1 e2 e3 e4
  refine ⟨t, n, s, fun h => hn ?_⟩
  rcases h with h | ⟨i, h⟩
  · exact ⟨0, h⟩
  · exact ⟨i+1, h⟩

/-- number of ones among the first k binary digits -/
noncomputable def ones : Nat → Int → Nat
  | 0, _ => 0
  | k+1, y => ones k y + (if bit k y = true then 1 else 0)

theorem ones_congr : ∀ (k : Nat) (x y : Int), cls k x = cls k y → ones k x = ones k y := by
  intro k
  induction k with
  | zero => intros; rfl
  | succ k ih =>
    intro x y h
    have := (cls_succ k x y).1 h
    simp only [ones]; rw [ih x y this.1, this.2]

theorem bdd_mono_const (f : Nat → Nat) (hm : ∀ k, f k ≤ f (k+1)) :
    ∀ d B k, f k + d = B → (∀ j, f j ≤ B) → ∃ K, ∀ j, K ≤ j → f (j+1) = f j := by
  have mono : ∀ i j, i ≤ j → f i ≤ f j := by
    intro i j h
    induction h with
    | refl => exact Nat.le_refl _
    | @step m _ ih => exact Nat.le_trans ih (hm m)
  intro d
  induction d with
  | zero =>
    intro B k h hB
    exact ⟨k, fun j hj => by have := mono k j hj; have := hB (j+1); have := hm j; omega⟩
  | succ d ih =>
    intro B k h hB
    by_cases hc : ∃ j, k ≤ j ∧ f (j+1) ≠ f j
    · obtain ⟨j, hj, hne⟩ := hc
      have h1 := mono k j hj; have h2 := hm j
      by_cases h3 : f (j+1) = f k + 1
      · exact ih B (j+1) (by omega) hB
      · -- larger jump: restart from the bound
        apply Classical.byContradiction; intro hno
        have up : ∀ n, ∃ m, n ≤ f m := by
          intro n
          induction n with
          | zero => exact ⟨0, Nat.zero_le _⟩
          | succ n ih' =>
            obtain ⟨m, hm'⟩ := ih'
            apply Classical.byContradiction; intro hu
            refine hno ⟨m, fun j hj => ?_⟩
            have a := mono m j hj
            have b := hm j
            have c : ¬ n+1 ≤ f (j+1) := fun h => hu ⟨_, h⟩
            omega
        obtain ⟨m, hm'⟩ := up (B+1)
        have := hB m; omega
    · refine ⟨k, fun j hj => ?_⟩
      apply Classical.byContradiction; intro h; exact hc ⟨j, hj, h⟩

/-- For every r: ℤ has a listing whose only monotone 4APs are T2 progressions at nodes whose residue
    has more than r binary ones. -/
theorem wall_ones (r : Nat) : ∃ f : Nat → Int, Lists f (fun _ => True) ∧
    OnlyT2Off (fun k y => ones k y ≤ r) f := by
  refine theoremC2 _ _ (fun N => ⟨(N:Int)+1, trivial, by omega⟩) ⟨fun n _ => (n:Int), ?_⟩
  intro w hw ha
  have wk : ∀ k m, k ≤ m → cls k (w m) = cls k (w k) := by
    intro k m h
    induction h with
    | refl => rfl
    | @step m h ih => exact (cls_mono h (hw m)).trans ih
  let f : Nat → Nat := fun k => ones k (w k)
  have fs : ∀ k, f (k+1) = f k + (if bit k (w (k+1)) = true then 1 else 0) := by
    intro k
    show ones k (w (k+1)) + _ = ones k (w k) + _
    rw [ones_congr k _ _ (hw k)]
  have fm : ∀ k, f k ≤ f (k+1) := fun k => by rw [fs]; omega
  have fmono : ∀ i j, i ≤ j → f i ≤ f j := by
    intro i j h
    induction h with
    | refl => exact Nat.le_refl _
    | @step m _ ih => exact Nat.le_trans ih (fm m)
  have fb : ∀ k, f k ≤ r := by
    intro k
    obtain ⟨j, hj, h⟩ := ha k
    have h' : ones j (w j) ≤ r := by rw [← ones_congr j _ _ (cls_cls j (w j))]; exact h
    exact Nat.le_trans (fmono k j hj) h'
  obtain ⟨K, hK⟩ := bdd_mono_const f fm r r 0 (by show 0 + r = r; omega) fb
  have hc : ∀ j, K ≤ j → cls j (w j) = cls K (w K) := by
    intro j hj
    induction hj with
    | refl => rfl
    | @step m h ih =>
      have h1 := hK m h
      rw [fs m] at h1
      have h2 : ¬ bit m (w (m+1)) = true := by
        intro e; rw [if_pos e] at h1; omega
      show cls (m+1) (w (m+1)) = _
      rw [cls_succ_val, if_neg h2, hw m, Int.add_zero]; exact ih
  have h0 : 0 ≤ cls K (w K) := Int.emod_nonneg _ (by have := two_pow_pos K; omega)
  refine ⟨(cls K (w K)).toNat, fun k => ?_⟩
  simp only
  rw [Int.toNat_of_nonneg h0]
  rcases Nat.le_total K k with h | h
  · rw [← hc k h, cls_cls]
  · rw [cls_mono h (cls_cls K (w K)), wk k K h]

#print axioms theoremN
#print axioms tame_countable
#print axioms theoremC1
#print axioms theoremC2
#print axioms nonneg_union
#print axioms V0_listing
#print axioms V0_has_T2
#print axioms wall
#print axioms wall_one
#print axioms wall_rank_two
#print axioms wall_ones
#print axioms finCl_of_tame

end NC
