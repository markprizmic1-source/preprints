/-
  Erdős #195, session 28, agent lean-1.  Theorem M (s28/gap-3/NOTES.md §9; s28/ver-2/NOTES.md §E),
  case Bad(S) = ∅.  Core Lean 4.14.0; imports GapTheorem.lean and GapStar.lean.
-/
import GapStar
open Classical

namespace Gap

/-! ## 1. Hypotheses -/

/-- No decreasing 4AP a > b > 2b−a > 3b−2a of X_S has a ≤ m, b ≥ −T, 3b−2a < −T. -/
def NoJump (S : Int → Prop) (m T : Int) : Prop :=
  ∀ a b, b < a → XS S a → XS S b → XS S (2*b-a) → XS S (3*b-2*a) → a ≤ m → -T ≤ b → -T ≤ 3*b-2*a

/-- K-crossing: a decreasing 4AP of X_S, first term positive, 0 not a term, jumping (K,K). -/
def Cross (S : Int → Prop) (K a b : Int) : Prop :=
  b < a ∧ XS S a ∧ XS S b ∧ XS S (2*b-a) ∧ XS S (3*b-2*a) ∧ 0 < a ∧ b ≠ 0 ∧
    a ≤ K ∧ -K ≤ b ∧ 3*b-2*a < -K

/-- K is good for the class r mod 2^L: at every node inside the class, all K-crossings start in
    the same child. -/
def GoodC (S : Int → Prop) (L : Nat) (r K : Int) : Prop :=
  ∀ k a b a' b', L ≤ k → Cross S K a b → Cross S K a' b' → split k a b → split k a' b' →
    cls k a = cls k a' → cls L a = r → bit k a = bit k a'

/-! ## 2. Preferences and the closure -/

def decl (P : Int → Prop) (L k : Nat) (r : Int) : Prop := meets P k r ∨ k < L

/-- first (preferred) child: stored value at branching nodes, the P-free child at one-child nodes,
    0 at P-free nodes of level < L, φ at free nodes. -/
noncomputable def prf (P : Int → Prop) (E φ : Nat → Int → Bool) (L k : Nat) (r : Int) : Bool :=
  if old P k r then E k r else if meets P k r then decide (∃ p, P p ∧ cls k p = r ∧ bit k p = false)
  else if k < L then false else φ k r

theorem prf_old {P E φ L k r} (h : old P k r) : prf P E φ L k r = E k r := by simp [prf, h]

theorem prf_one {P E φ L k r p} (h : ¬ old P k r) (hp : P p) (hr : cls k p = r) :
    prf P E φ L k r = !bit k p := by
  have hm : meets P k r := ⟨p, hp, hr⟩
  rw [prf, if_neg h, if_pos hm]
  cases hb : bit k p with
  | false => simp; exact ⟨p, hp, hr, hb⟩
  | true =>
    simp only [Bool.not_true, decide_eq_false_iff_not]
    intro ⟨q, hq, hqr, hqb⟩
    exact h ⟨p, q, hp, hq, hr, hqr, by simp [hb, hqb]⟩

theorem prf_free {P E φ L k r} (h : ¬ decl P L k r) : prf P E φ L k r = φ k r := by
  have h1 : ¬ meets P k r := fun h' => h (Or.inl h')
  have h2 : ¬ k < L := fun h' => h (Or.inr h')
  have h3 : ¬ old P k r := fun ⟨p, _, hp, _, hr, _⟩ => h1 ⟨p, hp, hr⟩
  rw [prf, if_neg h3, if_neg h1, if_neg h2]

/-- on declared nodes the preference does not depend on φ -/
theorem prf_decl {P E φ φ' L k r} (h : decl P L k r) : prf P E φ L k r = prf P E φ' L k r := by
  unfold prf
  by_cases h1 : old P k r
  · simp [h1]
  · by_cases h2 : meets P k r
    · simp [h1, h2]
    · have : k < L := by rcases h with h | h; exact absurd h h2; exact h
      simp [h1, h2, this]

def SatS (P : Int → Prop) (e : Nat → Int → Bool) (L : Nat) (K y x : Int) : Prop :=
  ∃ k, decl P L k (cls k y) ∧ cls k x = cls k y ∧ bit k y ≠ e k (cls k y) ∧
    bit k x = e k (cls k y) ∧ x ≤ 2*y + K
def FillS (P : Int → Prop) (gp : Int → Int → Int) (L : Nat) (y x : Int) : Prop :=
  ∃ c, L ≤ c ∧ ¬ meets P c (cls c y) ∧ cls c x = cls c y ∧ x ≤ gp (cls L y) y

/-- reachability -/
inductive RR (P : Int → Prop) (e : Nat → Int → Bool) (gp : Int → Int → Int) (L : Nat) (K : Int)
    (y : Int) : Int → Prop
  | refl : RR P e gp L K y y
  | step (z x : Int) : RR P e gp L K y z → 0 ≤ x → (SatS P e L K z x ∨ FillS P gp L z x) →
      RR P e gp L K y x

theorem RR.head {P e gp L K y z} (h0 : 0 ≤ z) (h : SatS P e L K y z ∨ FillS P gp L y z) {x}
    (hx : RR P e gp L K z x) : RR P e gp L K y x := by
  induction hx with
  | refl => exact RR.step _ _ RR.refl h0 h
  | step u v _ hv hs ih => exact RR.step _ _ ih hv hs

/-! ## 3. Finiteness of the closure -/

noncomputable def vm (P : Int → Prop) (e : Nat → Int → Bool) (L k : Nat) (x : Int) : Nat :=
  if decl P L k (cls k x) ∧ bit k x ≠ e k (cls k x) then 1 else 0
noncomputable def ptm (P : Int → Prop) (e : Nat → Int → Bool) (L : Nat) : Nat → Int → Nat
  | 0, _ => 0
  | k+1, x => 2 * ptm P e L k x + vm P e L k x

theorem vm_le (P e L k x) : vm P e L k x ≤ 1 := by unfold vm; split <;> omega

theorem ptm_congr (P e L) : ∀ (k : Nat) (x y : Int), cls k x = cls k y → ptm P e L k x = ptm P e L k y := by
  intro k
  induction k with
  | zero => intros; rfl
  | succ k ih =>
    intro x y h
    have := (cls_succ k x y).1 h
    simp only [ptm, vm]
    rw [ih x y this.1, this.1, this.2]

theorem ptm_sat {P e L k} {x y : Int} (ho : decl P L k (cls k y)) (hc : cls k x = cls k y)
    (hy : bit k y ≠ e k (cls k y)) (hx : bit k x = e k (cls k y)) :
    ∀ n, k < n → ptm P e L n x < ptm P e L n y := by
  intro n hn
  induction hn with
  | refl =>
    simp only [ptm]
    rw [ptm_congr P e L k x y hc]
    have h1 : vm P e L k x = 0 := by unfold vm; rw [hc]; simp [hx]
    have h2 : vm P e L k y = 1 := by unfold vm; simp [hy, ho]
    omega
  | step _ ih =>
    rename_i m _
    have := vm_le P e L m x
    simp only [ptm]; omega

theorem ptm_fill {P e L c} {x y : Int} (hL : L ≤ c) (hf : ¬ meets P c (cls c y))
    (hc : cls c x = cls c y) : ∀ n, ptm P e L n x = ptm P e L n y := by
  intro n
  induction n with
  | zero => rfl
  | succ n ih =>
    by_cases h : n + 1 ≤ c
    · exact ptm_congr P e L _ x y (cls_mono h hc)
    · have h0 : ∀ z, cls c z = cls c y → vm P e L n z = 0 := by
        intro z hz
        unfold vm
        rw [if_neg]
        intro ⟨hd, _⟩
        rcases hd with hd | hd
        · have := meets_mono (show c ≤ n by omega) hd
          rw [hz] at this; exact hf this
        · omega
      simp only [ptm]; rw [ih, h0 x hc, h0 y rfl]

theorem cls_far {k : Nat} {p q : Int} (h : cls k p = cls k q) (hne : p ≠ q) :
    (k:Int) < (p-q).natAbs := by
  have hk := lt_two_pow' k
  have e1 := Int.emod_add_ediv p ((2:Int)^k)
  have e2 := Int.emod_add_ediv q ((2:Int)^k)
  unfold cls at h
  rw [h] at e1
  generalize p / (2:Int)^k = X at *
  generalize q / (2:Int)^k = Y at *
  have hmul : (2:Int)^k * (X - Y) = p - q := by rw [Int.mul_sub]; omega
  rcases Int.lt_trichotomy X Y with h | h | h
  · have := Int.mul_le_mul_of_nonneg_left (show (1:Int) ≤ Y - X by omega) (show 0 ≤ (2:Int)^k by omega)
    rw [Int.mul_sub] at this hmul; omega
  · subst h; simp at hmul; omega
  · have := Int.mul_le_mul_of_nonneg_left (show (1:Int) ≤ X - Y by omega) (show 0 ≤ (2:Int)^k by omega)
    omega

/-- m is the first unmet level of x -/
def isL (P : Int → Prop) (x : Int) (m : Nat) : Prop :=
  ¬ meets P m (cls m x) ∧ ∀ j, j < m → meets P j (cls j x)

theorem isL_exists {P : Int → Prop} {x : Int} {B : Int} (hB : ∀ p, P p → -B ≤ p ∧ p ≤ B) (hx : ¬ P x) :
    ∃ m, isL P x m := by
  obtain ⟨m, h1, _, h3⟩ := least_nat (fun m => ¬ meets P m (cls m x)) (B.natAbs + x.natAbs) (by
    intro ⟨p, hp, hc⟩
    have := cls_far hc (fun e => hx (e ▸ hp))
    have := hB p hp
    omega)
  exact ⟨m, h1, fun j hj => Classical.byContradiction (h3 j hj)⟩

theorem collect {R : Int → Int → Prop} (p : Int → Prop) :
    ∀ n : Nat, (∀ z, 0 ≤ z → p z → ∃ B : Int, ∀ x, R z x → x ≤ B) →
      ∃ B : Int, ∀ z : Int, 0 ≤ z → z < n → p z → ∀ x, R z x → x ≤ B := by
  intro n h
  induction n with
  | zero => exact ⟨0, fun z a b => by omega⟩
  | succ n ih =>
    obtain ⟨B, hB⟩ := ih
    by_cases hp : p (n:Int)
    · obtain ⟨B', hB'⟩ := h n (by omega) hp
      refine ⟨B.natAbs + B'.natAbs, fun z a b c x hx => ?_⟩
      by_cases e : z = n
      · subst e; have := hB' x hx; omega
      · have := hB z a (by omega) c x hx; omega
    · refine ⟨B, fun z a b c x hx => ?_⟩
      by_cases e : z = n
      · subst e; exact absurd c hp
      · exact hB z a (by omega) c x hx

noncomputable def mu (P : Int → Prop) (e : Nat → Int → Bool) (L D : Nat) (x : Int) : Nat :=
  2 * ptm P e L D x + if P x then 1 else 0

/-- z is lower than y -/
def Low (P : Int → Prop) (e : Nat → Int → Bool) (L D : Nat) (z y : Int) : Prop :=
  mu P e L D z < mu P e L D y ∨
    (mu P e L D z = mu P e L D y ∧ ¬ P y ∧ ∃ i j, isL P z i ∧ isL P y j ∧ i < j)

theorem sat_low {P E φ L D K} {B : Int} (hB : ∀ p, P p → -B ≤ p ∧ p ≤ B)
    (hD : ∀ k r, old P k r → k < D) (hLD : L ≤ D) {y x : Int}
    (h : SatS P (prf P E φ L) L K y x) : Low P (prf P E φ L) L D x y := by
  obtain ⟨k, h1, h2, h3, h4, _⟩ := h
  have hP1 : ∀ z, (if P z then 1 else 0) ≤ 1 := fun z => by split <;> omega
  by_cases hk : k < D
  · left
    have := ptm_sat h1 h2 h3 h4 D hk
    have := hP1 x
    unfold mu; omega
  · have ho : ¬ old P k (cls k y) := fun h => hk (hD _ _ h)
    obtain ⟨p, hp, hpr⟩ : meets P k (cls k y) := by
      rcases h1 with h | h
      · exact h
      · omega
    have he := prf_one (E := E) (φ := φ) (L := L) ho hp hpr
    rw [he] at h3 h4
    have hyp : bit k p = bit k y := by
      revert h3; cases bit k y <;> cases bit k p <;> simp
    have hy1 : meets P (k+1) (cls (k+1) y) := ⟨p, hp, (cls_succ k p y).2 ⟨hpr, hyp⟩⟩
    have hx1 : ¬ meets P (k+1) (cls (k+1) x) := by
      intro ⟨q, hq, hqc⟩
      have := (cls_succ k q x).1 hqc
      apply ho
      refine ⟨p, q, hp, hq, hpr, this.1.trans h2, ?_⟩
      rw [this.2, h4]; cases bit k p <;> simp
    have hxP : ¬ P x := fun h => hx1 ⟨x, h, rfl⟩
    have hV := ptm_congr P (prf P E φ L) L D x y (cls_mono (by omega) h2)
    by_cases hyP : P y
    · left; unfold mu; rw [hV]; simp [hxP, hyP]
    · right
      refine ⟨by unfold mu; rw [hV]; simp [hxP, hyP], hyP, ?_⟩
      obtain ⟨i, hi⟩ := isL_exists hB hxP
      obtain ⟨j, hj⟩ := isL_exists hB hyP
      refine ⟨i, j, hi, hj, ?_⟩
      have hi1 : i ≤ k + 1 := by
        apply Classical.byContradiction; intro hc
        exact hx1 (hi.2 (k+1) (by omega))
      have hj1 : k + 1 < j := by
        apply Classical.byContradiction; intro hc
        exact hj.1 (meets_mono (by omega) hy1)
      omega

/-- same free class -/
def SameC (P : Int → Prop) (L : Nat) (x z : Int) : Prop :=
  ∃ c, L ≤ c ∧ ¬ meets P c (cls c x) ∧ cls c z = cls c x

theorem sameC_trans {P L x y z} (h1 : SameC P L x y) (h2 : SameC P L y z) : SameC P L x z := by
  obtain ⟨c, a1, a2, a3⟩ := h1
  obtain ⟨c', b1, b2, b3⟩ := h2
  by_cases h : c ≤ c'
  · exact ⟨c, a1, a2, (cls_mono h b3).trans a3⟩
  · have := cls_mono (show c' ≤ c by omega) a3
    exact ⟨c', b1, by rw [← this]; exact b2, b3.trans this⟩

theorem sameC_symm {P L x y} (h : SameC P L x y) : SameC P L y x := by
  obtain ⟨c, a1, a2, a3⟩ := h
  exact ⟨c, a1, by rw [a3]; exact a2, a3.symm⟩

theorem low_same {P e L D x y z} (hs : SameC P L y x) (h : Low P e L D z x) : Low P e L D z y := by
  obtain ⟨c, a1, a2, a3⟩ := hs
  have hxP : ¬ P x := fun h => a2 ⟨x, h, a3⟩
  have hyP : ¬ P y := fun h => a2 ⟨y, h, rfl⟩
  have hmu : mu P e L D x = mu P e L D y := by
    unfold mu; rw [ptm_fill a1 a2 a3 D]; simp [hxP, hyP]
  rcases h with h | ⟨h, _, i, j, hi, hj, hij⟩
  · left; omega
  · right
    refine ⟨by omega, hyP, i, j, hi, ⟨?_, ?_⟩, hij⟩
    all_goals
      have hjc : j ≤ c := by
        apply Classical.byContradiction; intro hc
        exact a2 (a3 ▸ hj.2 c (by omega))
    · rw [← cls_mono hjc a3]; exact hj.1
    · intro i' hi'
      rw [← cls_mono (show i' ≤ c by omega) a3]; exact hj.2 i' hi'

theorem isL_unique {P x i j} (h1 : isL P x i) (h2 : isL P x j) : i = j := by
  rcases Nat.lt_trichotomy i j with h | h | h
  · exact absurd (h2.2 i h) h1.1
  · exact h
  · exact absurd (h1.2 j h) h2.1

theorem low_wf (P e L D) (p : Int → Prop) (H : ∀ y, (∀ z, 0 ≤ z → Low P e L D z y → p z) → 0 ≤ y → p y) :
    ∀ y, 0 ≤ y → p y := by
  have main : ∀ n y, 0 ≤ y → mu P e L D y = n → p y := by
    intro n
    induction n using Nat.strongRecOn with
    | ind n ih =>
      have inner : ∀ m y, 0 ≤ y → mu P e L D y = n → isL P y m → p y := by
        intro m
        induction m using Nat.strongRecOn with
        | ind m ih2 =>
          intro y hy hn hm
          apply H y _ hy
          intro z hz hl
          rcases hl with hl | ⟨h, _, i, j, hi, hj, hij⟩
          · exact ih _ (by omega) z hz rfl
          · have := isL_unique hj hm
            exact ih2 i (by omega) z hz (by omega) hi
      intro y hy hn
      by_cases h : ∃ m, isL P y m
      · obtain ⟨m, hm⟩ := h; exact inner m y hy hn hm
      · apply H y _ hy
        intro z hz hl
        rcases hl with hl | ⟨_, _, _, j, _, hj, _⟩
        · exact ih _ (by omega) z hz rfl
        · exact absurd ⟨j, hj⟩ h
  exact fun y hy => main _ y hy rfl

/-- everything reachable from y is bounded -/
theorem RR_bounded {P E φ L D K} {B : Int} {gp : Int → Int → Int} (hK : 0 ≤ K)
    (hB : ∀ p, P p → -B ≤ p ∧ p ≤ B)
    (hD : ∀ k r, old P k r → k < D) (hLD : L ≤ D)
    (g1 : ∀ r y, y ≤ gp r y) (g3 : ∀ r x y, x ≤ gp r y → gp r x ≤ gp r y) :
    ∀ y, 0 ≤ y → ∃ B' : Int, ∀ x, RR P (prf P E φ L) gp L K y x → x ≤ B' := by
  apply low_wf P (prf P E φ L) L D
  intro y ih hy
  have key : ∀ x, RR P (prf P E φ L) gp L K y x →
      ((x = y ∨ SameC P L y x) ∧ x ≤ gp (cls L y) y ∧ 0 ≤ x) ∨
      ∃ z, 0 ≤ z ∧ z ≤ 2 * gp (cls L y) y + K ∧ Low P (prf P E φ L) L D z y ∧
        RR P (prf P E φ L) gp L K z x := by
    intro x h
    induction h with
    | refl => exact Or.inl ⟨Or.inl rfl, g1 _ _, hy⟩
    | step u x _ h0 hs ihx =>
      rcases ihx with ⟨h1, h2, h3⟩ | ⟨z, a1, a2, a3, a4⟩
      · rcases hs with hs | hs
        · right
          refine ⟨x, h0, ?_, ?_, RR.refl⟩
          · obtain ⟨_, _, _, _, _, h⟩ := hs; omega
          · have := sat_low hB hD hLD hs
            rcases h1 with h1 | h1
            · rw [← h1]; exact this
            · exact low_same h1 this
        · left
          obtain ⟨c, b1, b2, b3, b4⟩ := hs
          have hux : SameC P L u x := ⟨c, b1, b2, b3⟩
          refine ⟨Or.inr ?_, ?_, h0⟩
          · rcases h1 with h1 | h1
            · rw [← h1]; exact hux
            · exact sameC_trans h1 hux
          · have hr : cls L u = cls L y := by
              rcases h1 with h1 | ⟨c', d1, _, d3⟩
              · rw [h1]
              · exact cls_mono d1 d3
            rw [hr] at b4
            have := g3 _ _ _ h2
            omega
      · exact Or.inr ⟨z, a1, a2, a3, RR.step _ _ a4 h0 hs⟩
  obtain ⟨B', hB'⟩ := collect (R := fun z x => RR P (prf P E φ L) gp L K z x)
    (fun z => Low P (prf P E φ L) L D z y) (2 * gp (cls L y) y + K + 1).toNat ih
  refine ⟨B'.natAbs + (gp (cls L y) y).natAbs, fun x hx => ?_⟩
  rcases key x hx with h | ⟨z, a1, a2, a3, a4⟩
  · omega
  · have := hB' z a1 (by omega) a3 x a4; omega

end Gap
