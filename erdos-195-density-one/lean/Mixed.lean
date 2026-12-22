/- Mixed-node lemma. V-elements get a batch number β; batches have one sign (even: x ≥ 0, odd: x < 0, up to a shift e);
   X = child preferred by the nonnegative sign; the negative sign prefers the other child. -/
namespace Mixed
/-- x lies in the child preferred by its own sign -/
def Pref (X : Int → Prop) (x : Int) : Prop := (0 ≤ x ∧ X x) ∨ (x < 0 ∧ ¬ X x)

theorem pref_iff (X : Int → Prop) (x : Int) : Pref X x ↔ ((0 ≤ x) ↔ X x) := by
  unfold Pref
  by_cases h : 0 ≤ x
  · have : ¬ x < 0 := by omega
    simp [h, this]
  · have : x < 0 := by omega
    simp [h, this]

structure Batched (V X : Int → Prop) (lt : Int → Int → Prop) (β : Int → Nat) (e : Nat) : Prop where
  asym : ∀ x y, lt x y → ¬ lt y x
  /-- earlier batches come first -/
  bat  : ∀ x y, V x → V y → β x < β y → lt x y
  mono : ∀ x y, V x → V y → lt x y → β x ≤ β y
  sgn  : ∀ x, V x → (0 ≤ x ↔ (β x + e) % 2 = 0)
  /-- (i) a batch n of the sign of x lists x if |x| ≤ |y| for some y listed before the batch -/
  cov  : ∀ x y n, V x → V y → β y < n → (n + e) % 2 = (β x + e) % 2 → x.natAbs ≤ y.natAbs → β x ≤ n
  /-- (ii) y new in the non-preferred child: the preferred child is covered up to 2|y| + |z|, z = y or z older -/
  dom  : ∀ x y, V x → V y → (0 ≤ x ↔ 0 ≤ y) → Pref X x → ¬ Pref X y → x.natAbs ≤ 2 * y.natAbs → β x ≤ β y
  dom' : ∀ x y z, V x → V y → V z → (0 ≤ x ↔ 0 ≤ y) → Pref X x → ¬ Pref X y → β z < β y →
            x.natAbs ≤ 2 * y.natAbs + z.natAbs → β x ≤ β y
  /-- (iii) -/
  ord  : ∀ x y, V x → V y → β x = β y → Pref X x → ¬ Pref X y → lt x y

theorem mixed {V X lt β e} (H : Batched V X lt β e) {a b c d : Int}
    (va : V a) (vb : V b) (vc : V c) (vd : V d) (h1 : c = 2*b - a) (h2 : d = 2*c - b)
    (hac : X a ↔ X c) (hbd : X b ↔ X d) (hbc : X b ↔ ¬ X c)
    (ab : lt a b) (bc : lt b c) : lt d c := by
  have xa := hac
  have ma := H.mono a b va vb ab
  have mb := H.mono b c vb vc bc
  have sa := H.sgn a va
  have sb := H.sgn b vb
  have sc := H.sgn c vc
  have sd := H.sgn d vd
  have nab := H.asym a b ab
  have nbc := H.asym b c bc
  by_cases pc : Pref X c
  · -- c preferred: a, b, c in this order is impossible
    exfalso
    by_cases bs : (0 ≤ b ↔ 0 ≤ c)
    · have pb : ¬ Pref X b := by rw [pref_iff] at *; by_cases X c <;> by_cases X b <;> by_cases X a <;> by_cases X d <;> by_cases 0 ≤ c <;> simp_all
      have le : β c ≤ β b := by
        by_cases as : (0 ≤ a ↔ 0 ≤ c)
        · exact H.dom c b vc vb (by omega) pc pb (by omega)
        · have : β a < β b := by omega
          exact H.dom' c b a vc vb va (by omega) pc pb this (by omega)
      exact nbc (H.ord c b vc vb (by omega) pc pb)
    · have pb : Pref X b := by rw [pref_iff] at *; by_cases X c <;> by_cases X b <;> by_cases X a <;> by_cases X d <;> by_cases 0 ≤ c <;> simp_all
      have as : (0 ≤ a ↔ 0 ≤ b) := by omega
      have as' : ¬ (0 ≤ a ↔ 0 ≤ c) := by omega
      have pa : ¬ Pref X a := by rw [pref_iff] at *; by_cases X c <;> by_cases X b <;> by_cases X a <;> by_cases X d <;> by_cases 0 ≤ c <;> simp_all
      have ne : β a ≠ β b := fun h => nab (H.ord b a vb va h.symm pb pa)
      have := H.cov c a (β a + 1) vc va (by omega) (by omega) (by omega)
      omega
  · by_cases ds : (0 ≤ d ↔ 0 ≤ c)
    · have pd : Pref X d := by rw [pref_iff] at *; by_cases X c <;> by_cases X b <;> by_cases X a <;> by_cases X d <;> by_cases 0 ≤ c <;> simp_all
      have le : β d ≤ β c := by
        by_cases bs : (0 ≤ b ↔ 0 ≤ c)
        · exact H.dom d c vd vc ds pd pc (by omega)
        · have : β b < β c := by omega
          exact H.dom' d c b vd vc vb ds pd pc this (by omega)
      by_cases e1 : β d = β c
      · exact H.ord d c vd vc e1 pd pc
      · exact H.bat d c vd vc (by omega)
    · have bs : (0 ≤ b ↔ 0 ≤ c) := by omega
      have as : (0 ≤ a ↔ 0 ≤ c) := by omega
      have pb : Pref X b := by rw [pref_iff] at *; by_cases X c <;> by_cases X b <;> by_cases X a <;> by_cases X d <;> by_cases 0 ≤ c <;> simp_all
      have pa : ¬ Pref X a := by rw [pref_iff] at *; by_cases X c <;> by_cases X b <;> by_cases X a <;> by_cases X d <;> by_cases 0 ≤ c <;> simp_all
      have ne : β a ≠ β b := fun h => nab (H.ord b a vb va h.symm pb pa)
      have := H.cov d a (β a + 1) vd va (by omega) (by omega) (by omega)
      exact H.bat d c vd vc (by omega)
end Mixed
