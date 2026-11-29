module

public import Erdos195Bands.Base72
public import Erdos195Bands.ReinsertBinary
-- `import all`: the bodies of `L` and `top` are used in the computations below.
import all Erdos195Bands.Basic
import all Erdos195Bands.Base72
import all Erdos195Bands.ReinsertBinary

public section

/-!
# Proposition Z3′ at base `7/2`

The base-`7/2` Theorem H list (`t s = s + 1`, see `Base72.lean`).  `band7 x` is the index of the
band of `x`: `0` for `x = 0`, `2 * stage7 x + 1` for `x < 0`, `2 * stage7 x + 2` for `x > 0`.

`no_reinsertion_binary_zone_72`: if a bijection `g : ℕ ≃ ℤ` lists the points of `S7` in
increasing band index and lists `P₀ ∩ S7`, `N₁ ∩ S7`, `P₁ ∩ S7` (indices `2`, `3`, `4`) in binary
orders (Lopez's `BinaryOn`, arbitrary preferences), then one of the bottom-zone points
`532, 536, 540, 544` is a term of a monotone 4-term AP of `g`.  The proof is Lopez's proof of
Proposition Z3′ with a new witness table: the four points have digit patterns
`(d₂, z mod 8, d₃) = (1,4,0), (0,0,1), (1,4,1), (0,0,0)`.
-/

namespace Erdos195Bands
namespace Base72

/-- The band index at base `7/2`. -/
noncomputable def band7 (x : ℤ) : ℕ :=
  if x = 0 then 0 else if x < 0 then 2 * stage7 x + 1 else 2 * stage7 x + 2

private theorem rho_two7 {x : ℤ} (h : 4 ∣ x) : rho 2 x = 0 := by
  rw [← rho_eq_of_dvd 2 0 x (by simpa using h)]
  simp [rho]

private theorem top0_neg7 {x : ℤ} (h : 4 ∣ x) (hx : x < 0) : top tt 0 x = 4 := by
  simp [top, hx, L, rho_two7 h, tt]

private theorem top0_pos7 {x : ℤ} (h : 4 ∣ x) (hx : 0 < x) : top tt 0 x = 5 := by
  simp [top, not_lt.mpr hx.le, L, rho_two7 h, tt]

private theorem pow_bound7 (T : ℕ) (hT : 9 ≤ T) : 2 ^ T * 10000 ≤ 7 ^ T := by
  induction T, hT using Nat.le_induction with
  | base => norm_num
  | succ n hn ih =>
    rw [pow_succ, pow_succ]
    nlinarith [ih, Nat.zero_le (7 ^ n)]

private theorem lt_top1_7 {x : ℤ} (h : |x| < 10000) :
    (2 : ℤ) ^ top tt 1 x * |x| < (7 : ℤ) ^ top tt 1 x := by
  have h1 := (top_bounds tt 1 x).1
  have hT : 9 ≤ top tt 1 x := by simp [L, tt] at h1; omega
  have hb : (2 : ℤ) ^ top tt 1 x * 10000 ≤ (7 : ℤ) ^ top tt 1 x := by
    exact_mod_cast pow_bound7 _ hT
  have hpos : (0 : ℤ) < 2 ^ top tt 1 x := by positivity
  calc (2 : ℤ) ^ top tt 1 x * |x| < 2 ^ top tt 1 x * 10000 := mul_lt_mul_of_pos_left h hpos
    _ ≤ 7 ^ top tt 1 x := hb

/-- `N₀ ∪ {0}` (multiples of `4`): band `≤ 1`. -/
private theorem mem_low7 (x : ℤ) (h : 4 ∣ x ∧ -151 < x ∧ x ≤ 0) : x ∈ S7 ∧ band7 x ≤ 1 := by
  obtain ⟨h, h1, h2⟩ := h
  rcases h2.lt_or_eq with h2 | rfl
  · have hs : stage7 x = 0 :=
      stage7_eq_zero (by rw [top0_neg7 h h2, abs_of_neg h2]; norm_num; omega)
    exact ⟨not_zbot7_zero hs, by simp [band7, h2.ne, h2, hs]⟩
  · exact ⟨fun hz => hz.1 rfl, by simp [band7]⟩

/-- `P₀`: band `2`. -/
private theorem mem_P0_7 (x : ℤ) (h : 4 ∣ x ∧ 0 < x ∧ x < 525) : x ∈ S7 ∧ band7 x = 2 := by
  obtain ⟨h, h1, h2⟩ := h
  have hs : stage7 x = 0 :=
    stage7_eq_zero (by rw [top0_pos7 h h1, abs_of_pos h1]; norm_num; omega)
  exact ⟨not_zbot7_zero hs, by simp [band7, h1.ne', not_lt.mpr h1.le, hs]⟩

/-- `N₁ ∩ S7`: band `3`. -/
private theorem mem_N1_7 (x : ℤ) (h : 4 ∣ x ∧ -10000 < x ∧ x ≤ -344) : x ∈ S7 ∧ band7 x = 3 := by
  obtain ⟨h, h1, h2⟩ := h
  have hx : x < 0 := by omega
  have hs : stage7 x = 1 :=
    stage7_eq_one (by rw [top0_neg7 h hx, abs_of_neg hx]; norm_num; omega)
      (lt_top1_7 (by rw [abs_of_neg hx]; omega))
  exact ⟨not_zbot7_one hs (by rw [top0_neg7 h hx, abs_of_neg hx]; norm_num; omega),
    by simp [band7, hx.ne, hx, hs]⟩

/-- `P₁ ∩ S7`: band `4`. -/
private theorem mem_P1_7 (x : ℤ) (h : 4 ∣ x ∧ 1201 ≤ x ∧ x < 10000) : x ∈ S7 ∧ band7 x = 4 := by
  obtain ⟨h, h1, h2⟩ := h
  have hx : 0 < x := by omega
  have hs : stage7 x = 1 :=
    stage7_eq_one (by rw [top0_pos7 h hx, abs_of_pos hx]; norm_num; omega)
      (lt_top1_7 (by rw [abs_of_pos hx]; omega))
  exact ⟨not_zbot7_one hs (by rw [top0_pos7 h hx, abs_of_pos hx]; norm_num; omega),
    by simp [band7, hx.ne', not_lt.mpr hx.le, hs]⟩

private theorem zbot7_of {z : ℤ} (hz : z ≠ 0)
    (h0 : ¬ (2 : ℤ) ^ top tt 0 z * |z| < (7 : ℤ) ^ top tt 0 z)
    (h1 : (2 : ℤ) ^ top tt 1 z * |z| < (7 : ℤ) ^ top tt 1 z)
    (h2 : 7 * (2 : ℤ) ^ top tt 0 z * |z| < 16 * (7 : ℤ) ^ top tt 0 z) : Zbot7 z := by
  have hs := stage7_eq_one h0 h1
  refine ⟨hz, by rw [hs], ?_⟩
  rw [hs, Nat.sub_self]
  exact h2

/-- The four bottom-zone points used below. -/
theorem zbot7_zone (z : ℤ) (hz : z = 532 ∨ z = 536 ∨ z = 540 ∨ z = 544) : Zbot7 z := by
  rcases hz with rfl | rfl | rfl | rfl <;>
    exact zbot7_of (by norm_num) (by norm_num [top, L, rho, tt]) (by norm_num [top, L, rho, tt])
      (by norm_num [top, L, rho, tt])

private theorem ap4_7 {g : ℕ ≃ ℤ} {w₀ w₁ w₂ w₃ z : ℤ} (hd : w₁ ≠ w₀) (e₂ : w₂ = 2 * w₁ - w₀)
    (e₃ : w₃ = 3 * w₁ - 2 * w₀) (hz : w₀ = z ∨ w₁ = z ∨ w₂ = z ∨ w₃ = z)
    (h₁ : g.symm w₀ < g.symm w₁) (h₂ : g.symm w₁ < g.symm w₂) (h₃ : g.symm w₂ < g.symm w₃) :
    ∃ i j k l : ℕ, i < j ∧ j < k ∧ k < l ∧ (g i = z ∨ g j = z ∨ g k = z ∨ g l = z) ∧
      ∃ a d : ℤ, d ≠ 0 ∧ g i = a ∧ g j = a + d ∧ g k = a + 2 * d ∧ g l = a + 3 * d :=
  ⟨_, _, _, _, h₁, h₂, h₃, by simpa using hz, w₀, w₁ - w₀, sub_ne_zero.mpr hd, by simp, by simp,
    by rw [Equiv.apply_symm_apply, e₂]; ring, by rw [Equiv.apply_symm_apply, e₃]; ring⟩

/-- The three threats around `z` (T1: `z, y, x₁, x₂`; T2: `y₀, y₁, y₂, z`; T3: `c, z, w₁, w₂`). -/
private theorem combine7 (g : ℕ ≃ ℤ)
    (hband : ∀ x y : ℤ, x ∈ S7 → y ∈ S7 → band7 x < band7 y → g.symm x < g.symm y) {z : ℤ}
    (T1 : ∃ y x₁ x₂ : ℤ, (y ∈ S7 ∧ band7 y = 2) ∧ (x₁ ∈ S7 ∧ band7 x₁ = 3) ∧ y ≠ z ∧
      x₁ = 2 * y - z ∧ x₂ = 3 * y - 2 * z ∧ g.symm x₁ < g.symm x₂)
    (T2 : ∃ y₀ y₁ y₂ : ℤ, (y₀ ∈ S7 ∧ band7 y₀ ≤ 1) ∧ (y₁ ∈ S7 ∧ band7 y₁ = 2) ∧
      (y₂ ∈ S7 ∧ band7 y₂ = 2) ∧ y₂ ≠ z ∧ y₁ ≠ y₂ ∧
      y₀ = 2 * y₁ - y₂ ∧ z = 2 * y₂ - y₁ ∧ g.symm y₁ < g.symm y₂)
    (T3 : ∃ c w₁ w₂ : ℤ, (c ∈ S7 ∧ band7 c ≤ 1) ∧ (w₁ ∈ S7 ∧ band7 w₁ = 4) ∧ c ≠ z ∧
      w₁ = 2 * z - c ∧ w₂ = 3 * z - 2 * c ∧ g.symm w₁ < g.symm w₂) :
    ∃ i j k l : ℕ, i < j ∧ j < k ∧ k < l ∧ (g i = z ∨ g j = z ∨ g k = z ∨ g l = z) ∧
      ∃ a d : ℤ, d ≠ 0 ∧ g i = a ∧ g j = a + d ∧ g k = a + 2 * d ∧ g l = a + 3 * d := by
  obtain ⟨y, x₁, x₂, ⟨yS, yb⟩, ⟨x₁S, x₁b⟩, hyz, e₁, e₂, o₁⟩ := T1
  obtain ⟨y₀, y₁, y₂, ⟨y₀S, y₀b⟩, ⟨y₁S, y₁b⟩, ⟨y₂S, y₂b⟩, hy₂z, hy₁₂, e₃, e₄, o₂⟩ := T2
  obtain ⟨c, w₁, w₂, ⟨cS, cb⟩, ⟨w₁S, w₁b⟩, hcz, e₅, e₆, o₃⟩ := T3
  have ne (x y : ℤ) (h : x ≠ y) : g.symm x ≠ g.symm y := fun e => h (g.symm.injective e)
  rcases lt_or_gt_of_ne (ne z y hyz.symm) with h | h
  · exact ap4_7 hyz e₁ e₂ (Or.inl rfl) h (hband y x₁ yS x₁S (by omega)) o₁
  rcases lt_or_gt_of_ne (ne y₂ z hy₂z) with h' | h'
  · exact ap4_7 (by omega) (by omega) (by omega) (Or.inr (Or.inr (Or.inr rfl)))
      (hband y₀ y₁ y₀S y₁S (by omega)) o₂ h'
  · exact ap4_7 (Ne.symm hcz) e₅ e₆ (Or.inr (Or.inl rfl)) ((hband c y cS yS (by omega)).trans h)
      (h'.trans (hband y₂ w₁ y₂S w₁S (by omega))) o₃

private theorem orient7 {g : ℕ ≃ ℤ} {B : Set ℤ} {q : ℕ → ℤ → Bool}
    (hq : ∀ (j : ℕ) (x u : ℤ), u % 2 = 1 → x ∈ B → x + 2 ^ j * u ∈ B →
      (g.symm x < g.symm (x + 2 ^ j * u) ↔ (bit j x = 1 ↔ q j (x % 2 ^ j) = true)))
    (j : ℕ) (x u : ℤ) {y r : ℤ} {b : Bool} (hu : u % 2 = 1) (hy : x + 2 ^ j * u = y)
    (hr : x % 2 ^ j = r) (hb : bit j x = 1 ↔ b = true) (hx : x ∈ B) (hyB : y ∈ B)
    (hqb : q j r = b) : g.symm x < g.symm y := by
  subst hy hr hqb
  exact (hq j x u hu hx hyB).2 hb

private theorem pigeon7 (a b c a' b' c' a'' b'' c'' : Bool) :
    ((a = false ∨ b = true) ∧ (a' = false ∨ b' = true) ∧ (a'' = true ∨ b'' = false)) ∨
    ((a = true ∨ c = true) ∧ (a' = true ∨ c' = true) ∧ (a'' = false ∨ c'' = false)) ∨
    ((a = false ∨ b = false) ∧ (a' = false ∨ b' = false) ∧ (a'' = true ∨ b'' = true)) ∨
    ((a = true ∨ c = false) ∧ (a' = true ∨ c' = false) ∧ (a'' = false ∨ c'' = true)) := by
  cases a <;> cases b <;> cases c <;> cases a' <;> cases b' <;> cases c' <;> cases a'' <;>
    cases b'' <;> cases c'' <;> decide

/-- Closes the numeric side conditions of a witness. -/
local macro "wit7" : tactic => `(tactic| first
  | exact mem_low7 _ (by norm_num) | exact mem_P0_7 _ (by norm_num) | exact mem_N1_7 _ (by norm_num)
  | exact mem_P1_7 _ (by norm_num) | norm_num [bit])

/-- **Proposition Z3′ at base `7/2`.** -/
theorem no_reinsertion_binary_zone_72 (g : ℕ ≃ ℤ)
    (hband : ∀ x y : ℤ, x ∈ S7 → y ∈ S7 → band7 x < band7 y → g.symm x < g.symm y)
    (hP0 : BinaryOn g {x | x ∈ S7 ∧ band7 x = 2})
    (hN1 : BinaryOn g {x | x ∈ S7 ∧ band7 x = 3})
    (hP1 : BinaryOn g {x | x ∈ S7 ∧ band7 x = 4}) :
    ∃ z : ℤ, (z = 536 ∨ z = 540 ∨ z = 544 ∨ z = 532) ∧
      ∃ i j k l : ℕ, i < j ∧ j < k ∧ k < l ∧ (g i = z ∨ g j = z ∨ g k = z ∨ g l = z) ∧
        ∃ a d : ℤ, d ≠ 0 ∧ g i = a ∧ g j = a + d ∧ g k = a + 2 * d ∧ g l = a + 3 * d := by
  obtain ⟨q0, h0⟩ := hP0
  obtain ⟨q1, h1⟩ := hN1
  obtain ⟨q2, h2⟩ := hP1
  rcases pigeon7 (q1 2 0) (q1 3 0) (q1 3 4) (q0 2 0) (q0 3 0) (q0 3 4) (q2 2 0) (q2 3 0) (q2 3 4)
    with ⟨a, b, c⟩ | ⟨a, b, c⟩ | ⟨a, b, c⟩ | ⟨a, b, c⟩
  · -- `z = 536`
    refine ⟨536, Or.inl rfl, combine7 g hband (z := 536) ?_ ?_ ?_⟩
    · rcases a with a | a
      · refine ⟨4, (-528), (-1060), ?_, ?_, ?_, ?_, ?_, orient7 h1 2 (-528) (-133) ?_ ?_ ?_ ?_ ?_ ?_ a⟩ <;> wit7
      · refine ⟨16, (-504), (-1024), ?_, ?_, ?_, ?_, ?_, orient7 h1 3 (-504) (-65) ?_ ?_ ?_ ?_ ?_ ?_ a⟩ <;> wit7
    · rcases b with b | b
      · refine ⟨(-148), 80, 308, ?_, ?_, ?_, ?_, ?_, ?_, ?_, orient7 h0 2 80 57 ?_ ?_ ?_ ?_ ?_ ?_ b⟩ <;> wit7
      · refine ⟨(-112), 104, 320, ?_, ?_, ?_, ?_, ?_, ?_, ?_, orient7 h0 3 104 27 ?_ ?_ ?_ ?_ ?_ ?_ b⟩ <;> wit7
    · rcases c with c | c
      · refine ⟨(-132), 1204, 1872, ?_, ?_, ?_, ?_, ?_, orient7 h2 2 1204 167 ?_ ?_ ?_ ?_ ?_ ?_ c⟩ <;> wit7
      · refine ⟨(-144), 1216, 1896, ?_, ?_, ?_, ?_, ?_, orient7 h2 3 1216 85 ?_ ?_ ?_ ?_ ?_ ?_ c⟩ <;> wit7
  · -- `z = 540`
    refine ⟨540, Or.inr (Or.inl rfl), combine7 g hband (z := 540) ?_ ?_ ?_⟩
    · rcases a with a | a
      · refine ⟨8, (-524), (-1056), ?_, ?_, ?_, ?_, ?_, orient7 h1 2 (-524) (-133) ?_ ?_ ?_ ?_ ?_ ?_ a⟩ <;> wit7
      · refine ⟨4, (-532), (-1068), ?_, ?_, ?_, ?_, ?_, orient7 h1 3 (-532) (-67) ?_ ?_ ?_ ?_ ?_ ?_ a⟩ <;> wit7
    · rcases b with b | b
      · refine ⟨(-144), 84, 312, ?_, ?_, ?_, ?_, ?_, ?_, ?_, orient7 h0 2 84 57 ?_ ?_ ?_ ?_ ?_ ?_ b⟩ <;> wit7
      · refine ⟨(-108), 108, 324, ?_, ?_, ?_, ?_, ?_, ?_, ?_, orient7 h0 3 108 27 ?_ ?_ ?_ ?_ ?_ ?_ b⟩ <;> wit7
    · rcases c with c | c
      · refine ⟨(-128), 1208, 1876, ?_, ?_, ?_, ?_, ?_, orient7 h2 2 1208 167 ?_ ?_ ?_ ?_ ?_ ?_ c⟩ <;> wit7
      · refine ⟨(-124), 1204, 1868, ?_, ?_, ?_, ?_, ?_, orient7 h2 3 1204 83 ?_ ?_ ?_ ?_ ?_ ?_ c⟩ <;> wit7
  · -- `z = 544`
    refine ⟨544, Or.inr (Or.inr (Or.inl rfl)), combine7 g hband (z := 544) ?_ ?_ ?_⟩
    · rcases a with a | a
      · refine ⟨4, (-536), (-1076), ?_, ?_, ?_, ?_, ?_, orient7 h1 2 (-536) (-135) ?_ ?_ ?_ ?_ ?_ ?_ a⟩ <;> wit7
      · refine ⟨8, (-528), (-1064), ?_, ?_, ?_, ?_, ?_, orient7 h1 3 (-528) (-67) ?_ ?_ ?_ ?_ ?_ ?_ a⟩ <;> wit7
    · rcases b with b | b
      · refine ⟨(-140), 88, 316, ?_, ?_, ?_, ?_, ?_, ?_, ?_, orient7 h0 2 88 57 ?_ ?_ ?_ ?_ ?_ ?_ b⟩ <;> wit7
      · refine ⟨(-104), 112, 328, ?_, ?_, ?_, ?_, ?_, ?_, ?_, orient7 h0 3 112 27 ?_ ?_ ?_ ?_ ?_ ?_ b⟩ <;> wit7
    · rcases c with c | c
      · refine ⟨(-116), 1204, 1864, ?_, ?_, ?_, ?_, ?_, orient7 h2 2 1204 165 ?_ ?_ ?_ ?_ ?_ ?_ c⟩ <;> wit7
      · refine ⟨(-120), 1208, 1872, ?_, ?_, ?_, ?_, ?_, orient7 h2 3 1208 83 ?_ ?_ ?_ ?_ ?_ ?_ c⟩ <;> wit7
  · -- `z = 532`
    refine ⟨532, Or.inr (Or.inr (Or.inr rfl)), combine7 g hband (z := 532) ?_ ?_ ?_⟩
    · rcases a with a | a
      · refine ⟨8, (-516), (-1040), ?_, ?_, ?_, ?_, ?_, orient7 h1 2 (-516) (-131) ?_ ?_ ?_ ?_ ?_ ?_ a⟩ <;> wit7
      · refine ⟨12, (-508), (-1028), ?_, ?_, ?_, ?_, ?_, orient7 h1 3 (-508) (-65) ?_ ?_ ?_ ?_ ?_ ?_ a⟩ <;> wit7
    · rcases b with b | b
      · refine ⟨(-128), 92, 312, ?_, ?_, ?_, ?_, ?_, ?_, ?_, orient7 h0 2 92 55 ?_ ?_ ?_ ?_ ?_ ?_ b⟩ <;> wit7
      · refine ⟨(-116), 100, 316, ?_, ?_, ?_, ?_, ?_, ?_, ?_, orient7 h0 3 100 27 ?_ ?_ ?_ ?_ ?_ ?_ b⟩ <;> wit7
    · rcases c with c | c
      · refine ⟨(-144), 1208, 1884, ?_, ?_, ?_, ?_, ?_, orient7 h2 2 1208 169 ?_ ?_ ?_ ?_ ?_ ?_ c⟩ <;> wit7
      · refine ⟨(-148), 1212, 1892, ?_, ?_, ?_, ?_, ?_, orient7 h2 3 1212 85 ?_ ?_ ?_ ?_ ?_ ?_ c⟩ <;> wit7

/-- Existence form. -/
theorem no_reinsertion_binary_72 (g : ℕ ≃ ℤ)
    (hband : ∀ x y : ℤ, x ∈ S7 → y ∈ S7 → band7 x < band7 y → g.symm x < g.symm y)
    (hP0 : BinaryOn g {x | x ∈ S7 ∧ band7 x = 2})
    (hN1 : BinaryOn g {x | x ∈ S7 ∧ band7 x = 3})
    (hP1 : BinaryOn g {x | x ∈ S7 ∧ band7 x = 4}) :
    ∃ i j k l : ℕ, i < j ∧ j < k ∧ k < l ∧ ∃ a d : ℤ, d ≠ 0 ∧
      g i = a ∧ g j = a + d ∧ g k = a + 2 * d ∧ g l = a + 3 * d := by
  obtain ⟨_, -, i, j, k, l, hij, hjk, hkl, -, h⟩ :=
    no_reinsertion_binary_zone_72 g hband hP0 hN1 hP1
  exact ⟨i, j, k, l, hij, hjk, hkl, h⟩

end Base72
end Erdos195Bands
