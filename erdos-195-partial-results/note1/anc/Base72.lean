module

public import Erdos195Bands.Basic
-- `import all`: the bodies of `L` and `top` are used in the computations below.
import all Erdos195Bands.Basic

public section

/-!
# Proposition Z3 at base `7/2`

Lopez's Theorem H list with `t s = s + 1` and base `a = 7/2` instead of `3`.

* `stage7 x` is the least `k` with `|x| < (7/2) ^ top t k x`, i.e. `2 ^ T * |x| < 7 ^ T`.
* `rank7` is Lopez's `rank` with `stage7` in place of `stage`; listing `ℤ` by increasing `rank7`
  is the Theorem H list at base `7/2` (0 first, then per stage the negatives in increasing
  2-adic order and the positives in decreasing 2-adic order).
* `Zbot7` is the bottom zone at base `7/2`: `c = 2 + 1/a = 16/7`, so the condition
  `|x| < c * a ^ E` reads `7 * 2 ^ E * |x| < 16 * 7 ^ E`.

`no_reinsertion_72`: every bijection `g : ℕ ≃ ℤ` that keeps `S7 = ℤ \ Zbot7` in the order of
`rank7` has a monotone 4-term AP.  The witness is `-296 ∈ Zbot7`; wherever `g` puts it, one of
`(-296, 512, 1320, 2128)`, `(0, -148, -296, -444)`, `(-2088, -296, 1496, 3288)`,
`(214, 44, -126, -296)` is monotone.
-/

namespace Erdos195Bands
namespace Base72

/-- The modulus schedule `t s = s + 1` of Lopez's Theorem H instance. -/
abbrev tt : ℕ → ℕ := fun s => s + 1

theorem exists_stage7 (x : ℤ) : ∃ k, (2 : ℤ) ^ top tt k x * |x| < (7 : ℤ) ^ top tt k x := by
  refine ⟨x.natAbs, ?_⟩
  have hb1 := le_L tt x.natAbs
  have hb2 := (top_bounds tt x.natAbs x).1
  have hT : x.natAbs < top tt x.natAbs x := by omega
  have h1 : x.natAbs < 2 ^ top tt x.natAbs x :=
    hT.trans (Nat.lt_two_pow_self)
  have h2 : 2 ^ top tt x.natAbs x * x.natAbs < 2 ^ top tt x.natAbs x * 2 ^ top tt x.natAbs x :=
    Nat.mul_lt_mul_of_pos_left h1 (by positivity)
  have h3 : 2 ^ top tt x.natAbs x * 2 ^ top tt x.natAbs x ≤ 7 ^ top tt x.natAbs x := by
    rw [← mul_pow]
    exact Nat.pow_le_pow_left (by norm_num) _
  have h4 := h2.trans_le h3
  have h5 : ((2 ^ top tt x.natAbs x * x.natAbs : ℕ) : ℤ) < ((7 ^ top tt x.natAbs x : ℕ) : ℤ) := by
    exact_mod_cast h4
  push_cast at h5
  exact h5

/-- The stage of `x` at base `7/2`. -/
noncomputable def stage7 (x : ℤ) : ℕ := Nat.find (exists_stage7 x)

/-- Lopez's rank, with the base-`7/2` stage. -/
noncomputable def rank7 (x : ℤ) : ℕ :=
  if x = 0 then 0
  else if x < 0 then 2 ^ (NN tt (stage7 x) + 1) + rho (NN tt (stage7 x)) x
  else 2 ^ (NN tt (stage7 x) + 2) - 1 - rho (NN tt (stage7 x)) x

/-- The bottom zone at base `7/2` (`c = 16/7`). -/
def Zbot7 (x : ℤ) : Prop :=
  x ≠ 0 ∧ 1 ≤ stage7 x ∧
    7 * (2 : ℤ) ^ top tt (stage7 x - 1) x * |x| < 16 * (7 : ℤ) ^ top tt (stage7 x - 1) x

/-- `S = ℤ \ Z_bot` at base `7/2`. -/
def S7 : Set ℤ := {x | ¬ Zbot7 x}

theorem stage7_eq_zero {x : ℤ} (h : (2 : ℤ) ^ top tt 0 x * |x| < (7 : ℤ) ^ top tt 0 x) :
    stage7 x = 0 :=
  Nat.eq_zero_of_le_zero (Nat.find_min' (exists_stage7 x) h)

theorem stage7_eq_one {x : ℤ} (h0 : ¬ (2 : ℤ) ^ top tt 0 x * |x| < (7 : ℤ) ^ top tt 0 x)
    (h1 : (2 : ℤ) ^ top tt 1 x * |x| < (7 : ℤ) ^ top tt 1 x) : stage7 x = 1 := by
  have hle : stage7 x ≤ 1 := Nat.find_min' (exists_stage7 x) h1
  have hne : stage7 x ≠ 0 := by
    intro h
    have hs := Nat.find_spec (exists_stage7 x)
    have h' : Nat.find (exists_stage7 x) = 0 := h
    rw [h'] at hs
    exact h0 hs
  omega

theorem rank7_of_neg {x : ℤ} (hx : x < 0) :
    rank7 x = 2 * 2 ^ NN tt (stage7 x) + rho (NN tt (stage7 x)) x := by
  simp only [rank7, hx.ne, hx, ↓reduceIte, pow_succ]
  ring

theorem rank7_of_pos {x : ℤ} (hx : 0 < x) :
    rank7 x + 1 + rho (NN tt (stage7 x)) x = 4 * 2 ^ NN tt (stage7 x) := by
  have := rho_lt (NN tt (stage7 x)) x
  simp only [rank7, hx.ne', not_lt.mpr hx.le, ↓reduceIte]
  rw [show 2 ^ (NN tt (stage7 x) + 2) = 4 * 2 ^ NN tt (stage7 x) by ring]
  omega

theorem rank7_bounds_neg {x : ℤ} (hx : x < 0) :
    2 * 2 ^ NN tt (stage7 x) ≤ rank7 x ∧ rank7 x < 3 * 2 ^ NN tt (stage7 x) := by
  have := rho_lt (NN tt (stage7 x)) x
  rw [rank7_of_neg hx]
  omega

theorem rank7_bounds_pos {x : ℤ} (hx : 0 < x) :
    3 * 2 ^ NN tt (stage7 x) ≤ rank7 x ∧ rank7 x < 4 * 2 ^ NN tt (stage7 x) := by
  have := rho_lt (NN tt (stage7 x)) x
  have := rank7_of_pos hx
  omega

theorem rank7_bounds {x : ℤ} (hx : x ≠ 0) :
    2 * 2 ^ NN tt (stage7 x) ≤ rank7 x ∧ rank7 x < 4 * 2 ^ NN tt (stage7 x) := by
  rcases lt_or_gt_of_ne hx with h | h
  · have := rank7_bounds_neg h
    omega
  · have := rank7_bounds_pos h
    omega

/-- Earlier stages come first. -/
theorem rank7_lt_of_stage_lt {x y : ℤ} (hx : x ≠ 0) (hy : y ≠ 0) (h : stage7 x < stage7 y) :
    rank7 x < rank7 y := by
  have := four_mul_le tt h
  have := rank7_bounds hx
  have := rank7_bounds hy
  omega

/-- Within one stage, negatives come before positives. -/
theorem rank7_neg_pos {x y : ℤ} (hx : x < 0) (hy : 0 < y) (h : stage7 x = stage7 y) :
    rank7 x < rank7 y := by
  have a := rank7_bounds_neg hx
  have b := rank7_bounds_pos hy
  rw [h] at a
  omega

theorem rank7_zero_lt {y : ℤ} (hy : y ≠ 0) : rank7 0 < rank7 y := by
  have := rank7_bounds hy
  have h0 : rank7 0 = 0 := by simp [rank7]
  have : 0 < 2 * 2 ^ NN tt (stage7 y) := by positivity
  omega

theorem not_zbot7_zero {x : ℤ} (h : stage7 x = 0) : ¬ Zbot7 x := fun hz => by
  have := hz.2.1
  omega

theorem not_zbot7_one {x : ℤ} (h : stage7 x = 1)
    (h' : 16 * (7 : ℤ) ^ top tt 0 x ≤ 7 * (2 : ℤ) ^ top tt 0 x * |x|) : ¬ Zbot7 x := fun hz => by
  have := hz.2.2
  rw [h, Nat.sub_self] at this
  exact absurd this (not_lt.mpr h')

/-- `-296` lies in the bottom zone at base `7/2`. -/
theorem zbot7_m296 : Zbot7 (-296) := by
  have hs : stage7 (-296) = 1 :=
    stage7_eq_one (by norm_num [top, L, rho, tt]) (by norm_num [top, L, rho, tt])
  refine ⟨by norm_num, by rw [hs], ?_⟩
  rw [hs, Nat.sub_self]
  norm_num [top, L, rho, tt]

/-- The pattern: nine order relations among twelve integers force a monotone 4-term AP
through `-296`, wherever `-296` is listed. -/
theorem phi_m296 (g : ℕ ≃ ℤ)
    (h1 : g.symm 512 < g.symm 1320) (h2 : g.symm 1320 < g.symm 2128)
    (h3 : g.symm 0 < g.symm (-148)) (h4 : g.symm (-148) < g.symm 512)
    (h5 : g.symm (-2088) < g.symm (-444)) (h6 : g.symm 1496 < g.symm 3288)
    (h7 : g.symm 214 < g.symm 44) (h8 : g.symm 44 < g.symm (-126))
    (h9 : g.symm (-126) < g.symm 1496) :
    ∃ i j k l : ℕ, i < j ∧ j < k ∧ k < l ∧ ∃ a d : ℤ, d ≠ 0 ∧
      g i = a ∧ g j = a + d ∧ g k = a + 2 * d ∧ g l = a + 3 * d := by
  have ne (x y : ℤ) (h : x ≠ y) : g.symm x ≠ g.symm y := fun e => h (g.symm.injective e)
  rcases lt_or_gt_of_ne (ne (-296) 512 (by norm_num)) with ha | ha
  · -- `-296` before `512`: (-296, 512, 1320, 2128) is increasing
    exact ⟨_, _, _, _, ha, h1, h2, -296, 808, by norm_num, by simp, by simp, by simp, by simp⟩
  rcases lt_or_gt_of_ne (ne (-296) (-444) (by norm_num)) with hb | hb
  · -- `512` before `-296` before `-444`: (0, -148, -296, -444)
    exact ⟨_, _, _, _, h3, h4.trans ha, hb, 0, -148, by norm_num, by simp, by simp, by simp, by simp⟩
  rcases lt_or_gt_of_ne (ne (-296) 1496 (by norm_num)) with hc | hc
  · -- `-444` before `-296` before `1496`: (-2088, -296, 1496, 3288)
    exact ⟨_, _, _, _, h5.trans hb, hc, h6, -2088, 1792, by norm_num, by simp, by simp, by simp,
      by simp⟩
  · -- `1496` before `-296`: (214, 44, -126, -296)
    exact ⟨_, _, _, _, h7, h8, h9.trans hc, 214, -170, by norm_num, by simp, by simp, by simp,
      by simp⟩

/-- **Proposition Z3 at base `7/2`.**  No bijection `g : ℕ ≃ ℤ` that lists `S7` in the order of
`rank7` (the Theorem H list at base `7/2`, `t s = s + 1`) avoids monotone 4-term APs: the bottom
zone cannot be re-inserted. -/
theorem no_reinsertion_72 (g : ℕ ≃ ℤ)
    (hg : ∀ x y : ℤ, x ∈ S7 → y ∈ S7 → rank7 x < rank7 y → g.symm x < g.symm y) :
    ∃ i j k l : ℕ, i < j ∧ j < k ∧ k < l ∧ ∃ a d : ℤ, d ≠ 0 ∧
      g i = a ∧ g j = a + d ∧ g k = a + 2 * d ∧ g l = a + 3 * d := by
  have N0 : NN tt 0 = 16 := by norm_num [NN, L, tt]
  have N1 : NN tt 1 = 48 := by norm_num [NN, L, tt]
  -- stages
  have s148 : stage7 (-148) = 0 := stage7_eq_zero (by norm_num [top, L, rho, tt])
  have s214 : stage7 214 = 0 := stage7_eq_zero (by norm_num [top, L, rho, tt])
  have s44 : stage7 44 = 0 := stage7_eq_zero (by norm_num [top, L, rho, tt])
  have s512 : stage7 512 = 0 := stage7_eq_zero (by norm_num [top, L, rho, tt])
  have s2088 : stage7 (-2088) = 1 :=
    stage7_eq_one (by norm_num [top, L, rho, tt]) (by norm_num [top, L, rho, tt])
  have s444 : stage7 (-444) = 1 :=
    stage7_eq_one (by norm_num [top, L, rho, tt]) (by norm_num [top, L, rho, tt])
  have s126 : stage7 (-126) = 1 :=
    stage7_eq_one (by norm_num [top, L, rho, tt]) (by norm_num [top, L, rho, tt])
  have s1496 : stage7 1496 = 1 :=
    stage7_eq_one (by norm_num [top, L, rho, tt]) (by norm_num [top, L, rho, tt])
  have s3288 : stage7 3288 = 1 :=
    stage7_eq_one (by norm_num [top, L, rho, tt]) (by norm_num [top, L, rho, tt])
  have s1320 : stage7 1320 = 1 :=
    stage7_eq_one (by norm_num [top, L, rho, tt]) (by norm_num [top, L, rho, tt])
  have s2128 : stage7 2128 = 1 :=
    stage7_eq_one (by norm_num [top, L, rho, tt]) (by norm_num [top, L, rho, tt])
  -- membership in S7
  have z0 : (0 : ℤ) ∈ S7 := fun hz => hz.1 rfl
  have z148 : (-148 : ℤ) ∈ S7 := not_zbot7_zero s148
  have z214 : (214 : ℤ) ∈ S7 := not_zbot7_zero s214
  have z44 : (44 : ℤ) ∈ S7 := not_zbot7_zero s44
  have z512 : (512 : ℤ) ∈ S7 := not_zbot7_zero s512
  have z2088 : (-2088 : ℤ) ∈ S7 := not_zbot7_one s2088 (by norm_num [top, L, rho, tt])
  have z444 : (-444 : ℤ) ∈ S7 := not_zbot7_one s444 (by norm_num [top, L, rho, tt])
  have z126 : (-126 : ℤ) ∈ S7 := not_zbot7_one s126 (by norm_num [top, L, rho, tt])
  have z1496 : (1496 : ℤ) ∈ S7 := not_zbot7_one s1496 (by norm_num [top, L, rho, tt])
  have z3288 : (3288 : ℤ) ∈ S7 := not_zbot7_one s3288 (by norm_num [top, L, rho, tt])
  have z1320 : (1320 : ℤ) ∈ S7 := not_zbot7_one s1320 (by norm_num [top, L, rho, tt])
  have z2128 : (2128 : ℤ) ∈ S7 := not_zbot7_one s2128 (by norm_num [top, L, rho, tt])
  -- order relations inside half-bands (2-adic comparisons)
  have r2088 : rank7 (-2088) < rank7 (-444) := by
    rw [rank7_of_neg (by norm_num : (-2088 : ℤ) < 0), rank7_of_neg (by norm_num : (-444 : ℤ) < 0),
      s2088, s444, N1]
    have c := (rho_cmp 48 2 (by norm_num) (-2088) 411 (by norm_num)).1 (by simp [bit])
    norm_num at c
    omega
  have r214 : rank7 214 < rank7 44 := by
    have a := rank7_of_pos (x := 214) (by norm_num)
    have b := rank7_of_pos (x := 44) (by norm_num)
    have c := (rho_cmp 16 1 (by norm_num) 44 85 (by norm_num)).1 (by simp [bit])
    rw [s214, N0] at a
    rw [s44, N0] at b
    norm_num at c
    omega
  have r1320 : rank7 1320 < rank7 2128 := by
    have a := rank7_of_pos (x := 1320) (by norm_num)
    have b := rank7_of_pos (x := 2128) (by norm_num)
    have c := (rho_cmp 48 3 (by norm_num) 2128 (-101) (by norm_num)).1 (by simp [bit])
    rw [s1320, N1] at a
    rw [s2128, N1] at b
    norm_num at c
    omega
  have r1496 : rank7 1496 < rank7 3288 := by
    have a := rank7_of_pos (x := 1496) (by norm_num)
    have b := rank7_of_pos (x := 3288) (by norm_num)
    have c := (rho_cmp 48 8 (by norm_num) 3288 (-7) (by norm_num)).1 (by simp [bit])
    rw [s1496, N1] at a
    rw [s3288, N1] at b
    norm_num at c
    omega
  have key (x y : ℤ) (hx : x ∈ S7) (hy : y ∈ S7) (h : rank7 x < rank7 y) : g.symm x < g.symm y :=
    hg x y hx hy h
  exact phi_m296 g
    (key _ _ z512 z1320 (rank7_lt_of_stage_lt (by norm_num) (by norm_num) (by rw [s512, s1320]; norm_num)))
    (key _ _ z1320 z2128 r1320)
    (key _ _ z0 z148 (rank7_zero_lt (by norm_num)))
    (key _ _ z148 z512 (rank7_neg_pos (by norm_num) (by norm_num) (by rw [s148, s512])))
    (key _ _ z2088 z444 r2088)
    (key _ _ z1496 z3288 r1496)
    (key _ _ z214 z44 r214)
    (key _ _ z44 z126 (rank7_lt_of_stage_lt (by norm_num) (by norm_num) (by rw [s44, s126]; norm_num)))
    (key _ _ z126 z1496 (rank7_neg_pos (by norm_num) (by norm_num) (by rw [s126, s1496])))

end Base72
end Erdos195Bands
