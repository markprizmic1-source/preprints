/-
  Erdős #195, session 29, agent merge-1.  Theorem MC (all but countably many 2-adic points lie in a base ball
  ⇒ good listing), and sets S of lower density ≥ 1 − 2^(−k) with N₀ ∪ (−S) good.  Core Lean 4.14.0.
-/
import Online
open Classical

namespace Gap

/-! ## 1. The kernel theorem: the set of points without a playable ball is not countable, unless empty -/

theorem playable_emp : Playable emp :=
  ⟨fun _ P lt => P = emp ∧ lt = empR, ⟨
    fun _ P lt ⟨h1, h2⟩ => by
      subst h1; subst h2
      exact ⟨fun _ _ h => h.elim, fun _ h => h, fun _ _ _ h => h.elim, fun _ _ h => h.elim, 0, fun _ h => h.elim⟩,
    fun _ P lt ⟨h1, _⟩ x hx => by subst h1; exact hx,
    fun _ P lt ⟨_, h2⟩ a b h => by subst h2; exact h.elim,
    fun _ P lt ⟨h1, h2⟩ r => by
      subst h1; subst h2
      exact ⟨emp, empR, ⟨fun _ h => h, fun _ h => h.elim, fun _ h => h.elim, fun _ _ h => h.elim,
        fun _ _ h => h.elim⟩, rfl, rfl⟩⟩, fun _ => ⟨rfl, rfl⟩⟩

/-- the part of V in the class of c mod 2^k -/
def Ball (V : Int → Prop) (k : Nat) (c : Int) : Int → Prop := fun x => V x ∧ cls k x = cls k c

/-- inside an unplayable ball there is a deeper unplayable ball that avoids a given point p -/
theorem shrink {V : Int → Prop} {k c} (h : ¬ Playable (Ball V k c)) {p : Nat → Int} (hp : Coh p) :
    ∃ k' c', k < k' ∧ cls k c' = cls k c ∧ ¬ Playable (Ball V k' c') ∧ ¬ hb p k' c' := by
  -- p itself if it lies in the ball, otherwise the integer c
  obtain ⟨u, hu, huc, hup⟩ : ∃ u : Nat → Int, Coh u ∧ cls k (u k) = cls k c ∧
      ∀ j x, k ≤ j → Ck u j x → ¬ hb p (j+1) x := by
    by_cases hc : hb p k c
    · exact ⟨p, hp, hc.symm, fun j x _ hx => hx.2⟩
    · refine ⟨fun _ => c, fun _ => rfl, rfl, fun j x hj hx h => hc ?_⟩
      exact (cls_mono hj hx.1).symm.trans (hb_mono hp (by omega) h)
  obtain ⟨j, hj⟩ : ∃ j, ¬ Playable (fun x => Ball V k c x ∧ Ck u j x) :=
    Classical.byContradiction fun h' => h (chain hu fun j => Classical.byContradiction fun h'' => h' ⟨j, h''⟩)
  have hkj : k ≤ j := by
    apply Classical.byContradiction; intro hc
    apply hj
    refine playable_emp.mono fun x ⟨hx, cx⟩ => cx.2 (hb_mono hu (show j+1 ≤ k by omega) (hx.2.trans huc.symm))
  have s := step_bit j 0 (u (j+1)) (u (j+1) + (2:Int)^j * (2*0+1)) rfl
  generalize u (j+1) + (2:Int)^j * (2*0+1) = c' at s
  have e1 : cls j c' = cls j (u j) := s.1.trans (hu j)
  have cc : Ck u j c' := by
    refine ⟨e1, fun h => ?_⟩
    have := ((cls_succ j _ _).1 h).2
    rw [s.2] at this; cases h' : bit j (u (j+1)) <;> simp [h'] at this
  have hin : cls k c' = cls k c := (cls_mono hkj e1).trans ((coh_le hu hkj).trans huc)
  refine ⟨j+1, c', by omega, hin, fun hpl => hj ?_, hup j c' hkj cc⟩
  refine hpl.mono fun x ⟨hx, cx⟩ => ⟨hx.1, (cls_succ j _ _).2 ⟨cx.1.trans e1.symm, ?_⟩⟩
  have : bit j x ≠ bit j (u (j+1)) := fun h => cx.2 ((cls_succ j _ _).2 ⟨cx.1.trans (hu j).symm, h⟩)
  rw [s.2]; revert this; cases bit j x <;> cases bit j (u (j+1)) <;> simp

/-- **Kernel theorem.**  If every point of Z_2 outside a countable set {e 0, e 1, …} lies in a playable ball,
    then V is playable. -/
theorem kernel {V : Int → Prop} (e : Nat → Nat → Int) (he : ∀ n, Coh (e n))
    (H : ∀ z, Coh z → (∃ n, ∀ k, cls k (z k) = cls k (e n k)) ∨ ∃ k, Playable (Ball V k (z k))) : Playable V := by
  apply Classical.byContradiction; intro hV
  let T := {p : Nat × Int // ¬ Playable (Ball V p.1 p.2)}
  have ex : ∀ (n : Nat) (t : T), ∃ t' : T, t.1.1 < t'.1.1 ∧ cls t.1.1 t'.1.2 = cls t.1.1 t.1.2 ∧
      ¬ hb (e n) t'.1.1 t'.1.2 := by
    intro n t
    obtain ⟨k', c', h1, h2, h3, h4⟩ := shrink t.2 (he n)
    exact ⟨⟨(k', c'), h3⟩, h1, h2, h4⟩
  let q : Nat → T := fun n => Nat.rec ⟨(0, 0), fun h => hV (h.mono fun x hx => ⟨hx, cls_zero _ _⟩)⟩
    (fun n t => Classical.choose (ex n t)) n
  have hq : ∀ n, (q n).1.1 < (q (n+1)).1.1 ∧ cls (q n).1.1 (q (n+1)).1.2 = cls (q n).1.1 (q n).1.2 ∧
      ¬ hb (e n) (q (n+1)).1.1 (q (n+1)).1.2 := fun n => Classical.choose_spec (ex n (q n))
  have kn : ∀ n, n ≤ (q n).1.1 := by
    intro n
    induction n with
    | zero => exact Nat.zero_le _
    | succ n ih => have := (hq n).1; omega
  have nest : ∀ m n, m ≤ n → (q m).1.1 ≤ (q n).1.1 ∧ cls (q m).1.1 (q n).1.2 = cls (q m).1.1 (q m).1.2 := by
    intro m n h
    induction h with
    | refl => exact ⟨Nat.le_refl _, rfl⟩
    | step _ ih =>
      rename_i j _
      exact ⟨Nat.le_trans ih.1 (Nat.le_of_lt (hq j).1), (cls_mono ih.1 (hq j).2.1).trans ih.2⟩
  have hz : Coh (fun k => (q k).1.2) := fun k => cls_mono (kn k) (hq k).2.1
  rcases H _ hz with ⟨n, h⟩ | ⟨k, h⟩
  · apply (hq n).2.2
    have h1 := h (q (n+1)).1.1
    have h2 := (nest (n+1) (q (n+1)).1.1 (kn (n+1))).2
    exact h2.symm.trans h1
  · refine (q k).2 (h.mono fun x hx => ⟨hx.1, cls_mono (kn k) hx.2⟩)

/-! ## 2. Base balls -/

/-- hypotheses (C) and (O) of Theorem M, with Bad(S) = ∅ -/
def MType (S : Int → Prop) : Prop := (∀ m N : Int, ∃ T, N ≤ T ∧ NoJump S m T) ∧ BadEmpty S

/-- the class c mod 2^k, rescaled to ℤ, or its mirror image under y ↦ −1−y, is part of N₀ ∪ (−S), S of Theorem-M type -/
def BaseBall (V : Int → Prop) (k : Nat) (c : Int) : Prop :=
  ∃ S, MType S ∧ ((∀ y, V (cls k c + (2:Int)^k * y) → XS S y) ∨ (∀ y, V (cls k c + (2:Int)^k * y) → XS S (-1-y)))

theorem scale {q r : Int} (h0 : 0 ≤ r) (h1 : r < q) (x : Int) :
    (0 ≤ q*x+r ↔ 0 ≤ x) ∧ x.natAbs ≤ (q*x+r).natAbs + 1 := by
  by_cases hx : 0 ≤ x
  · have := Int.mul_le_mul_of_nonneg_right (show 1 ≤ q by omega) hx
    omega
  · have a := Int.mul_le_mul_of_nonneg_right (show 1 ≤ q by omega) (show 0 ≤ -x-1 by omega)
    have b : q * (-x-1) = -(q*x) - q := by rw [Int.mul_sub, Int.mul_neg]; omega
    rw [b] at a; omega

theorem playable_base {V k c} (h : BaseBall V k c) : Playable (Ball V k c) := by
  obtain ⟨S, ⟨h1, h2⟩, h⟩ := h
  have P := playable_M S h1 h2
  have hq := two_pow_pos k
  have r0 : 0 ≤ cls k c := Int.emod_nonneg _ (by omega)
  have r1 : cls k c < (2:Int)^k := Int.emod_lt_of_pos _ hq
  have form : ∀ x, cls k x = cls k c → x = (2:Int)^k * (x / (2:Int)^k) + cls k c := by
    intro x hx
    have := Int.emod_add_ediv x ((2:Int)^k)
    rw [← hx]; unfold cls; omega
  have com : ∀ y, cls k c + (2:Int)^k * y = (2:Int)^k * y + cls k c := fun y => Int.add_comm _ _
  rcases h with h | h
  · have A := playable_affine P ((2:Int)^k) (cls k c) (by omega) false (by
      intro s x; unfold Sg; rw [(scale r0 r1 x).1]; simp) (fun x => (scale r0 r1 x).2)
    refine A.mono fun x ⟨vx, cx⟩ => ⟨x / (2:Int)^k, h _ ?_, form x cx⟩
    rw [com, ← form x cx]; exact vx
  · have e : ∀ x, -(2:Int)^k * x + (cls k c - (2:Int)^k) = (2:Int)^k * (-1-x) + cls k c := by
      intro x; rw [Int.mul_sub, Int.neg_mul]; omega
    have A := playable_affine P (-(2:Int)^k) (cls k c - (2:Int)^k) (by omega) true (by
      intro s x; unfold Sg; rw [e, (scale r0 r1 (-1-x)).1]
      cases s <;> simp <;> omega) (fun x => by
        rw [e]
        by_cases hx : 0 ≤ x
        · have a := Int.mul_le_mul_of_nonneg_right (show 1 ≤ (2:Int)^k by omega) hx
          have b : (2:Int)^k * (-1-x) = -((2:Int)^k * x) - (2:Int)^k := by rw [Int.mul_sub]; omega
          rw [b]; omega
        · have a := Int.mul_le_mul_of_nonneg_right (show 1 ≤ (2:Int)^k by omega) (show 0 ≤ -1-x by omega)
          omega)
    refine A.mono fun x ⟨vx, cx⟩ => ⟨-1 - x / (2:Int)^k, h _ ?_, ?_⟩
    · rw [com, ← form x cx]; exact vx
    · rw [e, show -1 - (-1 - x / (2:Int)^k) = x / (2:Int)^k by omega]; exact form x cx

/-! ## 3. Theorem MC -/

/-- **Theorem MC.**  V ⊆ ℤ unbounded above.  If every point z of Z_2 outside a countable set {e 0, e 1, …} lies in a
    base ball of V, then V has a listing (order type ω) without a monotone 4-term arithmetic progression. -/
theorem theorem_MC (V : Int → Prop) (inf : ∀ L : Int, ∃ x, V x ∧ L < x) (e : Nat → Nat → Int) (he : ∀ n, Coh (e n))
    (H : ∀ z, Coh z → (∃ n, ∀ k, cls k (z k) = cls k (e n k)) ∨ ∃ k, BaseBall V k (z k)) :
    ∃ f : Nat → Int, IsListing f V ∧ ¬ HasMono4AP f :=
  good_of_playable (kernel e he fun z hz => (H z hz).imp id fun ⟨k, h⟩ => ⟨k, playable_base h⟩) inf

/-- arbitrarily large good K (condition of Theorem G*) give Theorem-M type -/
theorem mtype_of_good {S : Int → Prop} (G : ∀ N : Int, ∃ K, N ≤ K ∧ Good S K) : MType S := by
  refine ⟨?_, fun z _ => ⟨0, ?_⟩⟩
  · intro m N
    obtain ⟨K, h1, h2⟩ := G (N.natAbs + 2 * m.natAbs)
    exact ⟨K, by omega, noJump_of_good h2 (by omega) (by omega) (by omega)⟩
  · intro N
    obtain ⟨K, h1, h2⟩ := G N.natAbs
    refine ⟨K, by omega, ?_⟩
    intro k a b a' b' _ hcr
    exfalso
    have nj := noJump_of_good (m := 0) h2 (by omega) (by omega) (by omega)
    obtain ⟨c1, c2, c3, c4, c5, c6, c7, c8, c9, c10⟩ := hcr
    have hSd : S (-(3*b-2*a)) := by rcases c5 with h | h; omega; exact h
    have k2 := h2.1 _ hSd
    by_cases hb0 : 0 ≤ b
    · omega
    · have hSb : S (-b) := by rcases c3 with h | h; omega; exact h
      have hSc : S (-(2*b-a)) := by rcases c4 with h | h; omega; exact h
      have k1 := h2.1 _ hSc
      by_cases hcK : -(2*b-a) ≤ K
      · omega
      · refine h2.2 (-b) (-(2*b-a)) hSb hSc ?_ (by omega) (by omega) (by omega)
        have : 2 * -(2*b-a) - -b = -(3*b-2*a) := by omega
        rw [this]; exact hSd

theorem mtype_three {S : Int → Prop} (G : ∀ N : Int, ∃ K, N ≤ K ∧ ∀ s, S s → ¬ (K < s ∧ s ≤ 3*K)) : MType S := by
  apply mtype_of_good
  intro N
  obtain ⟨K, h1, h2⟩ := G N.natAbs
  exact ⟨K, by omega, fun s hs hc => h2 s hs (by omega), fun s1 s2 _ hs2 _ a b c => h2 s2 hs2 (by omega)⟩

/-- **Theorem C again**: it is enough that all but countably many points of Z_2 have a ball on which V has one sign. -/
theorem theorem_C (V : Int → Prop) (inf : ∀ L : Int, ∃ x, V x ∧ L < x) (e : Nat → Nat → Int) (he : ∀ n, Coh (e n))
    (H : ∀ z, Coh z → (∃ n, ∀ k, cls k (z k) = cls k (e n k)) ∨
      ∃ k, (∀ x, V x → cls k x = cls k (z k) → 0 ≤ x) ∨ (∀ x, V x → cls k x = cls k (z k) → x < 0)) :
    ∃ f : Nat → Int, IsListing f V ∧ ¬ HasMono4AP f := by
  refine theorem_MC V inf e he fun z hz => (H z hz).imp id fun ⟨k, h⟩ => ⟨k, fun _ => False, ?_, ?_⟩
  · exact mtype_three fun N => ⟨N, Int.le_refl _, fun s h => h.elim⟩
  · have hq := two_pow_pos k
    have r0 : 0 ≤ cls k (z k) := Int.emod_nonneg _ (by omega)
    have r1 : cls k (z k) < (2:Int)^k := Int.emod_lt_of_pos _ hq
    have c : ∀ y, cls k (cls k (z k) + (2:Int)^k * y) = cls k (z k) := by
      intro y; unfold cls; rw [Int.add_mul_emod_self_left, Int.emod_emod]
    refine h.imp (fun h y hy => Or.inl ?_) (fun h y hy => Or.inl ?_)
    · have := h _ hy (c y)
      rw [Int.add_comm] at this; exact (scale r0 r1 y).1.1 this
    · have := h _ hy (c y)
      rw [Int.add_comm] at this
      have := (scale r0 r1 y).1
      omega

/-! ## 4. Lower density above 1 − ε -/

/-- number of s with 1 ≤ s ≤ X and p s -/
noncomputable def cnt (p : Int → Prop) : Nat → Nat
  | 0 => 0
  | X+1 => cnt p X + if p ((X:Int)+1) then 1 else 0

/-- block starts -/
def An (q : Int) (n : Nat) : Int := 2 * q * (100:Int)^n

/-- the deleted numbers: in the n-th block (A, 3A], A = 2q·100^n, only those ≡ n mod q -/
def Del (q : Int) (s : Int) : Prop := ∃ n : Nat, An q n < s ∧ s ≤ 3 * An q n ∧ ∃ v, s = n + q * v

/-- S = {s ≥ 1 : s not deleted} -/
def Sd (q : Int) (s : Int) : Prop := 1 ≤ s ∧ ¬ Del q s

theorem An_succ (q n) : An q (n+1) = 100 * An q n := by
  unfold An; rw [Int.pow_succ, ← Int.mul_assoc]; omega

theorem An_ge {q : Int} (hq : 0 < q) : ∀ n, 2*q ≤ An q n := by
  intro n
  induction n with
  | zero => simp [An]
  | succ n ih => rw [An_succ]; omega

theorem An_mono {q : Int} (hq : 0 < q) {m n : Nat} (h : m ≤ n) : An q m ≤ An q n := by
  induction h with
  | refl => exact Int.le_refl _
  | step _ ih => rename_i j _; rw [An_succ]; have := An_ge hq j; omega

theorem del_block {q : Int} (hq : 0 < q) {n : Nat} {s : Int} (h : Del q s) (h1 : An q n < s) (h2 : s ≤ An q (n+1)) :
    s ≤ 3 * An q n ∧ ∃ v, s = n + q * v := by
  obtain ⟨m, a, b, c⟩ := h
  have : m = n := by
    rcases Nat.lt_trichotomy m n with h | h | h
    · have := An_mono hq (show m+1 ≤ n from h); rw [An_succ] at this
      have := An_ge hq m; omega
    · exact h
    · have := An_mono hq (show n+1 ≤ m from h); omega
  subst this; exact ⟨b, c⟩

/-- counting inside a block -/
theorem cnt_block {q : Int} (hq : 0 < q) (n A : Nat) (hA : (A:Int) = An q n) : ∀ j : Nat, (j:Int) ≤ 2 * An q n →
    ∃ u t : Int, (A:Int) + j - n = q*u + t ∧ 0 ≤ t ∧ t < q ∧ q * cnt (Del q) (A+j) + t ≤ q * cnt (Del q) A + j + q - 1 := by
  intro j
  have hg := An_ge hq n
  induction j with
  | zero =>
    intro _
    have a := Int.emod_add_ediv ((A:Int)-n) q
    have b := Int.emod_nonneg ((A:Int)-n) (show q ≠ 0 by omega)
    have c := Int.emod_lt_of_pos ((A:Int)-n) hq
    exact ⟨((A:Int)-n)/q, ((A:Int)-n)%q, by simp; omega, b, c, by simp; omega⟩
  | succ j ih =>
    intro hj
    obtain ⟨u, t, h1, h2, h3, h4⟩ := ih (by omega)
    have e : cnt (Del q) (A+(j+1)) = cnt (Del q) (A+j) + if Del q (((A+j : Nat):Int)+1) then 1 else 0 := rfl
    rw [e]
    by_cases hd : Del q (((A+j : Nat):Int)+1)
    · rw [if_pos hd]
      obtain ⟨_, v, hv⟩ := del_block hq hd (n := n) (by omega) (by rw [An_succ]; omega)
      have e1 : q * (v - u) = t + 1 := by rw [Int.mul_sub]; omega
      have hw : 1 ≤ v - u := by
        apply Classical.byContradiction; intro hc
        have := Int.mul_le_mul_of_nonneg_left (show v - u ≤ 0 by omega) (Int.le_of_lt hq)
        rw [e1] at this; omega
      have := Int.mul_le_mul_of_nonneg_left hw (Int.le_of_lt hq)
      refine ⟨v, 0, by omega, by omega, hq, ?_⟩
      have e2 : q * ((cnt (Del q) (A+j) + 1 : Nat) : Int) = q * cnt (Del q) (A+j) + q := by
        rw [Int.ofNat_add, Int.mul_add]; simp
      rw [e2]; omega
    · rw [if_neg hd]
      have ht : t + 1 < q := by
        apply Classical.byContradiction; intro hc
        apply hd
        refine ⟨n, by omega, by omega, u+1, ?_⟩
        rw [Int.mul_add]; omega
      refine ⟨u, t+1, by omega, by omega, ht, ?_⟩
      rw [Nat.add_zero]; omega

theorem cnt_flat {q : Int} (hq : 0 < q) (n B : Nat) (hB : (B:Int) = 3 * An q n) : ∀ j : Nat, (B:Int) + j ≤ An q (n+1) →
    cnt (Del q) (B+j) = cnt (Del q) B := by
  intro j
  have hg := An_ge hq n
  induction j with
  | zero => intro _; rfl
  | succ j ih =>
    intro hj
    have e : cnt (Del q) (B+(j+1)) = cnt (Del q) (B+j) + if Del q (((B+j : Nat):Int)+1) then 1 else 0 := rfl
    have hd : ¬ Del q (((B+j : Nat):Int)+1) := fun hd => by
      have := (del_block hq hd (n := n) (by omega) (by omega)).1
      omega
    rw [e, if_neg hd, ih (by omega), Nat.add_zero]

theorem cnt_start {q : Int} : ∀ X : Nat, (X:Int) ≤ 2*q → 0 < q → cnt (Del q) X = 0 := by
  intro X
  induction X with
  | zero => intros; rfl
  | succ X ih =>
    intro h hq
    have e : cnt (Del q) (X+1) = cnt (Del q) X + if Del q ((X:Int)+1) then 1 else 0 := rfl
    rw [e, if_neg, ih (by omega) hq]
    intro ⟨n, h1, _⟩
    have := An_ge hq n; omega

theorem cnt_in {q : Int} (hq : 0 < q) (n A : Nat) (hA : (A:Int) = An q n) (h : 2 * (q * cnt (Del q) A) ≤ A) :
    ∀ j : Nat, (A:Int) + j ≤ An q (n+1) → q * cnt (Del q) (A+j) ≤ A + j ∧ q * cnt (Del q) (A+j) ≤ 3 * A := by
  intro j hj
  have hg := An_ge hq n
  by_cases hc : (j:Int) ≤ 2 * An q n
  · obtain ⟨u, t, _, h2, _, h4⟩ := cnt_block hq n A hA j hc
    omega
  · obtain ⟨u, t, _, h2, _, h4⟩ := cnt_block hq n A hA (2*A) (by omega)
    have e : A + j = (A + 2*A) + (j - 2*A) := by omega
    have := cnt_flat hq n (A+2*A) (by omega) (j-2*A) (by omega)
    rw [e, this]; omega

theorem cnt_An {q : Int} (hq : 0 < q) : ∀ n A : Nat, (A:Int) = An q n → 2 * (q * cnt (Del q) A) ≤ A := by
  intro n
  induction n with
  | zero =>
    intro A hA
    rw [cnt_start A (by rw [hA]; simp [An]) hq]; simp; omega
  | succ n ih =>
    intro A hA
    have hg := An_ge hq n
    have hs := An_succ q n
    have hA0 : ((An q n).toNat : Int) = An q n := by omega
    have := cnt_in hq n (An q n).toNat hA0 (ih _ hA0) (A - (An q n).toNat) (by omega)
    rw [show (An q n).toNat + (A - (An q n).toNat) = A by omega] at this
    omega

/-- at most X/q of the numbers 1, …, X are deleted, for every X -/
theorem cnt_le {q : Int} (hq : 0 < q) (X : Nat) : q * cnt (Del q) X ≤ X := by
  by_cases h : (X:Int) ≤ 2*q
  · rw [cnt_start X h hq]; simp; omega
  · have big : ∀ n : Nat, (n:Int) < An q n := by
      intro n
      induction n with
      | zero => have := An_ge hq 0; omega
      | succ n ih => rw [An_succ]; omega
    obtain ⟨m, h1, _, h3⟩ := least_nat (fun n => (X:Int) ≤ An q n) X (Int.le_of_lt (big X))
    cases m with
    | zero => exfalso; apply h; simpa [An] using h1
    | succ n =>
      have h4 : An q n < X := Int.not_le.1 (h3 n (by omega))
      have hA0 : ((An q n).toNat : Int) = An q n := by have := An_ge hq n; omega
      have h1 : (X:Int) ≤ An q (n+1) := h1
      have := (cnt_in hq n _ hA0 (cnt_An hq n _ hA0) (X - (An q n).toNat) (by omega)).1
      rw [show (An q n).toNat + (X - (An q n).toNat) = X by omega] at this
      omega

theorem cnt_congr {p p' : Int → Prop} (h : ∀ s, 1 ≤ s → (p s ↔ p' s)) : ∀ X, cnt p X = cnt p' X := by
  intro X
  induction X with
  | zero => rfl
  | succ X ih => simp only [cnt]; rw [ih, propext (h ((X:Int)+1) (by omega))]

/-- **Density above 1 − ε.**  For every k the explicit set S = Sd (2^k) satisfies: among 1, …, X at most X/2^k numbers
    are missing from S, for EVERY X (so S has lower density ≥ 1 − 2^(−k)), and N₀ ∪ (−S) has a listing of
    order type ω without a monotone 4-term arithmetic progression. -/
theorem density (k : Nat) :
    (∀ X : Nat, (2:Int)^k * cnt (fun s => ¬ Sd ((2:Int)^k) s) X ≤ X) ∧
    ∃ f : Nat → Int, IsListing f (fun x => 0 ≤ x ∨ Sd ((2:Int)^k) (-x)) ∧ ¬ HasMono4AP f := by
  have hq := two_pow_pos k
  constructor
  · intro X
    rw [cnt_congr (p' := Del ((2:Int)^k)) (fun s hs => ?_) X]
    · exact cnt_le hq X
    · unfold Sd
      constructor
      · intro h; exact Classical.byContradiction fun h' => h ⟨hs, h'⟩
      · exact fun h h' => h'.2 h
  · refine theorem_MC (fun x => 0 ≤ x ∨ Sd ((2:Int)^k) (-x)) (fun L => ⟨L.natAbs + 1, Or.inl (by omega), by omega⟩)
      (fun _ _ => 0) (fun _ _ => rfl) fun z _ => Or.inr ⟨k, ?_⟩
    generalize hr : cls k (z k) = r
    have r0 : 0 ≤ r := by rw [← hr]; exact Int.emod_nonneg _ (by omega)
    have r1 : r < (2:Int)^k := by rw [← hr]; exact Int.emod_lt_of_pos _ hq
    unfold BaseBall
    rw [hr]
    generalize (2:Int)^k = q at *
    refine ⟨fun y => Sd q (q*y - r), mtype_three ?_, Or.inl ?_⟩
    · intro N
      -- block index n ≡ −r mod q, n ≥ N
      have a := Int.emod_add_ediv (-r) q
      have b := Int.emod_nonneg (-r) (show q ≠ 0 by omega)
      have hm := Int.mul_le_mul_of_nonneg_right (show 1 ≤ q by omega) (show (0:Int) ≤ N.natAbs by omega)
      obtain ⟨n, hn⟩ : ∃ n : Nat, (n:Int) = (-r) % q + q * N.natAbs := ⟨((-r) % q + q * N.natAbs).toNat, by omega⟩
      have big : ∀ n : Nat, (n:Int) < (100:Int)^n := by
        intro n
        induction n with
        | zero => simp
        | succ n ih => rw [Int.pow_succ]; omega
      have hb := big n
      refine ⟨2 * (100:Int)^n, by omega, ?_⟩
      intro y hy ⟨h1, h2⟩
      have hAn : An q n = q * (2 * (100:Int)^n) := by
        unfold An; rw [Int.mul_comm 2 q, Int.mul_assoc]
      have m1 := Int.mul_le_mul_of_nonneg_left (show 2 * (100:Int)^n + 1 ≤ y by omega) (Int.le_of_lt hq)
      have m2 := Int.mul_le_mul_of_nonneg_left h2 (Int.le_of_lt hq)
      rw [Int.mul_add] at m1
      rw [Int.mul_left_comm] at m2
      refine hy.2 ⟨n, by omega, by omega, y + (-r)/q - N.natAbs, ?_⟩
      rw [Int.mul_sub, Int.mul_add]; omega
    · intro y hy
      rcases hy with h | h
      · rw [Int.add_comm] at h; exact Or.inl ((scale r0 r1 y).1.1 h)
      · refine Or.inr ?_
        have : q * -y - r = -(r + q*y) := by rw [Int.mul_neg]; omega
        show Sd q (q * -y - r)
        rw [this]; exact h

end Gap

#print axioms Gap.kernel
#print axioms Gap.theorem_MC
#print axioms Gap.theorem_C
#print axioms Gap.density
