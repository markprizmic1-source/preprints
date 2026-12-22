/-
  Erdős #195, session 28, agent lean-1.  Consequences of Theorem M:
  the statement with Bad(S) = ∅ over Z_2, Theorem G* again, and gap-9's bounded-gap example.
  Core Lean 4.14.0; imports ThmM.lean.
-/
import ThmM
open Classical

namespace Gap

/-! ## 1. Bad(S) = ∅ in its 2-adic form (compactness of Z_2) -/

/-- the class r mod 2^k has arbitrarily large good K -/
def ClsGood (S : Int → Prop) (k : Nat) (r : Int) : Prop := ∀ N : Int, ∃ K, N ≤ K ∧ GoodC S k r K

theorem clsGood_mono {S k k'} {x : Int} (h : k ≤ k') (hg : ClsGood S k (cls k x)) :
    ClsGood S k' (cls k' x) := by
  intro N
  obtain ⟨K, h1, h2⟩ := hg N
  refine ⟨K, h1, ?_⟩
  intro i a b a' b' hi c1 c2 s1 s2 hc hr
  exact h2 i a b a' b' (by omega) c1 c2 s1 s2 hc (cls_mono h hr)

/-- z : ℕ → ℤ is a point of Z_2, given by z k mod 2^k (coherent) -/
def Coh (z : Nat → Int) : Prop := ∀ k, cls k (z (k+1)) = cls k (z k)

/-- Bad(S) = ∅: every point of Z_2 lies in a class with arbitrarily large good K -/
def BadEmpty (S : Int → Prop) : Prop := ∀ z, Coh z → ∃ k, ClsGood S k (cls k (z k))

theorem uniform_of_badEmpty {S : Int → Prop} (h : BadEmpty S) : ∃ L, ∀ r, ClsGood S L r := by
  let fine : Nat → Int → Prop := fun k x => ∃ L, k ≤ L ∧ ∀ y, cls k y = cls k x → ClsGood S L (cls L y)
  have down : ∀ k x, ¬ fine k x → ∃ x', cls k x' = cls k x ∧ ¬ fine (k+1) x' := by
    intro k x hx
    apply Classical.byContradiction
    intro hno
    have hf : ∀ x', cls k x' = cls k x → fine (k+1) x' := fun x' e =>
      Classical.byContradiction fun h' => hno ⟨x', e, h'⟩
    have hs := step_bit k 0 x (x + (2:Int)^k * (2*0+1)) rfl
    obtain ⟨L1, a1, a2⟩ := hf x rfl
    obtain ⟨L2, b1, b2⟩ := hf _ hs.1
    apply hx
    refine ⟨L1 + L2, by omega, ?_⟩
    intro y hy
    by_cases hb : bit k y = bit k x
    · exact clsGood_mono (by omega) (a2 y ((cls_succ k _ _).2 ⟨hy, hb⟩))
    · refine clsGood_mono (show L2 ≤ L1 + L2 by omega) (b2 y ((cls_succ k _ _).2 ⟨hy.trans hs.1.symm, ?_⟩))
      rw [hs.2]; exact bnot_ne.2 hb
  have root : fine 0 0 := by
    apply Classical.byContradiction
    intro h0
    let q : (k : Nat) → {x : Int // ¬ fine k x} := fun k => Nat.rec ⟨0, h0⟩
      (fun k s => ⟨Classical.choose (down k s.1 s.2), (Classical.choose_spec (down k s.1 s.2)).2⟩) k
    have hq : Coh (fun k => (q k).1) := fun k => (Classical.choose_spec (down k (q k).1 (q k).2)).1
    obtain ⟨k, hk⟩ := h _ hq
    exact (q k).2 ⟨k, Nat.le_refl _, fun y hy => by rw [hy]; exact hk⟩
  obtain ⟨L, _, hL⟩ := root
  refine ⟨L, fun r N => ?_⟩
  by_cases hr : ∃ y, cls L y = r
  · obtain ⟨y, hy⟩ := hr
    rw [← hy]; exact hL y (cls_zero _ _) N
  · exact ⟨N, Int.le_refl _, fun k a b a' b' _ _ _ _ _ _ e => absurd ⟨a, e⟩ hr⟩

/-- **Theorem M for Bad(S) = ∅.** -/
theorem theorem_M_bad_empty (S : Int → Prop) (hC : ∀ m N : Int, ∃ T, N ≤ T ∧ NoJump S m T)
    (hO : BadEmpty S) :
    ∃ f : Nat → Int, IsListing f (fun x => 0 ≤ x ∨ S (-x)) ∧ ¬ HasMono4AP f :=
  let ⟨L, hL⟩ := uniform_of_badEmpty hO
  theorem_M S L hC hL

/-! ## 2. Theorem G* follows from Theorem M -/

theorem noJump_of_good {S : Int → Prop} {K m : Int} (hK : Good S K) (hm : 2*m ≤ K) (h0 : 0 ≤ K) (hmK : m ≤ K) :
    NoJump S m K := by
  intro a b hab ha hb hc hd h1 h2
  apply Classical.byContradiction
  intro h3
  have neg : ∀ x, x < 0 → XS S x → S (-x) := fun x hx h => by
    rcases h with h | h
    · omega
    · exact h
  have hSd := neg _ (by omega) hd
  have hd' := hK.1 _ hSd
  by_cases hb0 : 0 ≤ b
  · omega
  have hSb := neg b (by omega) hb
  have hSc := neg _ (by omega) hc
  have hc' := hK.1 _ hSc
  by_cases ha0 : 0 ≤ a
  · by_cases hcK : -(2*b-a) ≤ K
    · omega
    · refine hK.2 (-b) (-(2*b-a)) hSb hSc ?_ (by omega) (by omega) (by omega)
      have : 2 * -(2*b-a) - -b = -(3*b-2*a) := by omega
      rw [this]; exact hSd
  · omega

theorem gap_star_of_M (S : Int → Prop) (G : ∀ N : Int, ∃ K, N ≤ K ∧ Good S K) :
    ∃ f : Nat → Int, IsListing f (fun x => 0 ≤ x ∨ S (-x)) ∧ ¬ HasMono4AP f := by
  apply theorem_M S 0
  · intro m N
    obtain ⟨K, h1, h2⟩ := G (N.natAbs + 2 * m.natAbs)
    exact ⟨K, by omega, noJump_of_good h2 (by omega) (by omega) (by omega)⟩
  · intro r N
    obtain ⟨K, h1, h2⟩ := G N.natAbs
    refine ⟨K, by omega, ?_⟩
    -- a good K has no K-crossing at all
    intro k a b a' b' _ hcr
    obtain ⟨c1, c2, c3, c4, c5, c6, c7, c8, c9, c10⟩ := hcr
    exfalso
    by_cases hb0 : 0 ≤ b
    · have hSd : S (-(3*b-2*a)) := by rcases c5 with h | h; omega; exact h
      have := h2.1 _ hSd
      omega
    · have hSb : S (-b) := by rcases c3 with h | h; omega; exact h
      have hSc : S (-(2*b-a)) := by rcases c4 with h | h; omega; exact h
      have hSd : S (-(3*b-2*a)) := by rcases c5 with h | h; omega; exact h
      have k1 := h2.1 _ hSc
      have k2 := h2.1 _ hSd
      by_cases hcK : -(2*b-a) ≤ K
      · omega
      · refine h2.2 (-b) (-(2*b-a)) hSb hSc ?_ (by omega) (by omega) (by omega)
        have : 2 * -(2*b-a) - -b = -(3*b-2*a) := by omega
        rw [this]; exact hSd

/-! ## 3. Bounded gaps (gap-9 §14): alternate parities on blocks of ratio ≥ 6 -/

/-- s lies in block j = [T j, T (j+1)) and s ≡ j mod 2 -/
def Alt (T : Nat → Int) (s : Int) : Prop := ∃ j : Nat, T j ≤ s ∧ s < T (j+1) ∧ (s - j) % 2 = 0

section
variable {T : Nat → Int} (h0 : 1 ≤ T 0) (h6 : ∀ j, 6 * T j ≤ T (j+1))
include h0 h6

theorem T_big : ∀ j : Nat, (j:Int) + 1 ≤ T j := by
  intro j
  induction j with
  | zero => simpa using h0
  | succ j ih => have := h6 j; omega

theorem T_mono {i j : Nat} (h : i ≤ j) : T i ≤ T j := by
  induction h with
  | refl => exact Int.le_refl _
  | step _ ih =>
    rename_i m _
    have := h6 m; have := T_big h0 h6 m
    show T i ≤ T (m+1); omega

theorem alt_block {j : Nat} {s : Int} (hs : Alt T s) (h1 : T j ≤ s) (h2 : s < T (j+1)) :
    (s - j) % 2 = 0 := by
  obtain ⟨i, a, b, c⟩ := hs
  have : i = j := by
    rcases Nat.lt_trichotomy i j with h | h | h
    · have := T_mono h0 h6 (show i+1 ≤ j from h); omega
    · exact h
    · have := T_mono h0 h6 (show j+1 ≤ i from h); omega
  rw [← this]; exact c

/-- N₀ together with −s, s ∈ Alt T, has a 4AP-free listing. -/
theorem alternating_blocks :
    ∃ f : Nat → Int, IsListing f (fun x => 0 ≤ x ∨ Alt T (-x)) ∧ ¬ HasMono4AP f := by
  apply theorem_M (Alt T) 1
  · intro m N
    let i := m.natAbs + N.natAbs
    have b1 := T_big h0 h6 i
    have b2 := h6 i
    have b3 := h6 (i+1)
    have hi : (i:Int) = m.natAbs + N.natAbs := by show ((m.natAbs + N.natAbs : Nat) : Int) = _; omega
    refine ⟨T (i+1) - 1, by omega, ?_⟩
    intro a b hab ha hb _ hd h1 h2
    apply Classical.byContradiction
    intro h3
    by_cases hb0 : 0 ≤ b
    · omega
    have hSb : Alt T (-b) := by rcases hb with h | h; omega; exact h
    have hSd : Alt T (-(3*b-2*a)) := by rcases hd with h | h; omega; exact h
    have p1 := alt_block h0 h6 (j := i) hSb (by omega) (by omega)
    have p2 := alt_block h0 h6 (j := i+1) hSd (by omega) (by omega)
    omega
  · intro r N
    obtain ⟨j, hj1, hj2⟩ : ∃ j : Nat, N ≤ j ∧ ((j:Int) - r) % 2 ≠ 0 := by
      by_cases h : ((N.natAbs : Int) - r) % 2 = 0
      · exact ⟨N.natAbs + 1, by omega, by omega⟩
      · exact ⟨N.natAbs, by omega, h⟩
    have b1 := T_big h0 h6 j
    have b3 := h6 j
    refine ⟨T j - 1, by omega, ?_⟩
    intro k a b a' b' hk hcr _ hs _ _ hr
    exfalso
    obtain ⟨c1, c2, c3, c4, c5, c6, c7, c8, c9, c10⟩ := hcr
    have hSd : Alt T (-(3*b-2*a)) := by rcases c5 with h | h; omega; exact h
    have p := alt_block h0 h6 (j := j) hSd (by omega) (by omega)
    have hab := cls_mono hk hs.1
    simp only [cls, Int.pow_succ, Int.pow_zero, Int.one_mul] at hab hr
    omega

/-- Inside a block exactly one of s, s+1 lies in Alt T (hence density 1/2; the limit itself is not formalised). -/
theorem alt_pairs {j : Nat} {s : Int} (h1 : T j ≤ s) (h2 : s + 1 < T (j+1)) :
    (Alt T s ∧ ¬ Alt T (s+1)) ∨ (¬ Alt T s ∧ Alt T (s+1)) := by
  by_cases p : (s - j) % 2 = 0
  · refine Or.inl ⟨⟨j, h1, by omega, p⟩, fun h => ?_⟩
    have := alt_block h0 h6 (j := j) h (by omega) h2; omega
  · exact Or.inr ⟨fun h => p (alt_block h0 h6 h h1 (by omega)), ⟨j, by omega, h2, by omega⟩⟩

/-- Alt T has gaps at most 2: one of s, s+1, s+2 lies in it, for every s ≥ T 0. -/
theorem alt_gaps {s : Int} (hs : T 0 ≤ s) : Alt T s ∨ Alt T (s+1) ∨ Alt T (s+2) := by
  obtain ⟨n, h1, _, h3⟩ := least_nat (fun n => s < T n) s.natAbs (by
    show s < T s.natAbs
    have := T_big h0 h6 s.natAbs; omega)
  have h1 : s < T n := h1
  cases n with
  | zero => omega
  | succ j =>
    have h4 : T j ≤ s := Int.not_lt.1 (h3 j (by omega))
    by_cases p : (s - j) % 2 = 0
    · exact Or.inl ⟨j, h4, h1, p⟩
    by_cases q : s + 1 < T (j+1)
    · exact Or.inr (Or.inl ⟨j, by omega, q, by omega⟩)
    · have := h6 (j+1)
      have := T_big h0 h6 (j+1)
      by_cases p' : (s + 1 - ((j+1 : Nat):Int)) % 2 = 0
      · exact Or.inr (Or.inl ⟨j+1, by omega, by omega, p'⟩)
      · exact Or.inr (Or.inr ⟨j+1, by omega, by omega, by omega⟩)

end

/-- Concrete instance T j = 6^j. -/
theorem bounded_gaps : ∃ S : Int → Prop, (∀ s, 1 ≤ s → S s ∨ S (s+1) ∨ S (s+2)) ∧
    ∃ f : Nat → Int, IsListing f (fun x => 0 ≤ x ∨ S (-x)) ∧ ¬ HasMono4AP f := by
  have h0 : (1:Int) ≤ (fun j : Nat => (6:Int)^j) 0 := by simp
  have h6 : ∀ j, 6 * (fun j : Nat => (6:Int)^j) j ≤ (fun j : Nat => (6:Int)^j) (j+1) := by
    intro j; show 6 * (6:Int)^j ≤ (6:Int)^(j+1); rw [Int.pow_succ]; omega
  exact ⟨Alt (fun j => (6:Int)^j), fun s hs => alt_gaps h0 h6 (by simpa using hs),
    alternating_blocks h0 h6⟩

end Gap

#print axioms Gap.theorem_M_bad_empty
#print axioms Gap.gap_star_of_M
#print axioms Gap.alternating_blocks
#print axioms Gap.alt_pairs
#print axioms Gap.bounded_gaps
