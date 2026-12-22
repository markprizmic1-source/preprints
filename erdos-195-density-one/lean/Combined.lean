/-
  Erdős #195.  The combined criterion, exactly as printed in the paper: base balls (Theorem M type) and
  balls with windows (condition (H)) may be mixed freely, up to a countable set of points of Z_2.
  Core Lean 4.14.0.
-/
import MC
import DP
open Classical
namespace Gap

/-- the mirror image of a playable set is playable -/
theorem mirror_playable {V : Int → Prop} (h : Playable V) : Playable (fun y => V (-1-y)) := by
  have A := playable_affine h (-1) (-1) (by omega) true (by
    intro s x; unfold Sg; cases s <;> simp <;> omega) (fun x => by omega)
  exact A.mono fun x hx => ⟨-1-x, hx, by omega⟩

/-- a playable infinite set has a good listing (no assumption on which side is unbounded) -/
theorem good_of_playable' {V : Int → Prop} (h : Playable V) (inf : ∀ N : Nat, ∃ x, V x ∧ N < x.natAbs) :
    ∃ f : Nat → Int, IsListing f V ∧ ¬ HasMono4AP f := by
  by_cases up : ∀ L : Int, ∃ x, V x ∧ L < x
  · exact good_of_playable h up
  · obtain ⟨L, hL⟩ := Classical.not_forall.1 up
    have down : ∀ M : Int, ∃ x, V (-1-x) ∧ M < x := by
      intro M
      obtain ⟨x, vx, hx⟩ := inf (L.natAbs + M.natAbs + 2)
      have : ¬ L < x := fun h => hL ⟨x, vx, h⟩
      exact ⟨-1-x, by rw [show -1-(-1-x) = x by omega]; exact vx, by omega⟩
    obtain ⟨f, ⟨f1, f2⟩, f3⟩ := good_of_playable (mirror_playable h) down
    refine ⟨fun n => -1 - f n, ⟨fun i j h => f1 i j (by have h : -1 - f i = -1 - f j := h; omega), fun x => ?_⟩, ?_⟩
    · have this : V (-1-(-1-x)) ↔ ∃ i, f i = -1-x := f2 (-1-x)
      rw [show -1-(-1-x) = x by omega] at this
      refine this.trans ⟨fun ⟨i, hi⟩ => ⟨i, by show -1 - f i = x; omega⟩, fun ⟨i, hi⟩ => ⟨i, by have hi : -1 - f i = x := hi; omega⟩⟩
    · intro ⟨i1, i2, i3, i4, a, d, l1, l2, l3, hd, e1, e2, e3, e4⟩
      have e1 : -1 - f i1 = a := e1
      have e2 : -1 - f i2 = a + d := e2
      have e3 : -1 - f i3 = a + 2*d := e3
      have e4 : -1 - f i4 = a + 3*d := e4
      exact f3 ⟨i1, i2, i3, i4, -1-a, -d, l1, l2, l3, by omega, by omega, by omega, by omega, by omega⟩

/-- **Combined criterion.**  V infinite; every point of Z_2 outside a countable set {e 0, e 1, …} has a ball c mod 2^k
    that is a base ball of V, or on which V, or its mirror image under x ↦ −1−x, satisfies condition (H) (`Windows`).
    Then V has a listing of order type ω with no monotone 4-term arithmetic progression. -/
theorem combined (V : Int → Prop) (inf : ∀ N : Nat, ∃ x, V x ∧ N < x.natAbs)
    (e : Nat → Nat → Int) (he : ∀ n, Coh (e n))
    (H : ∀ z, Coh z → (∃ n, ∀ k, cls k (z k) = cls k (e n k)) ∨
      ∃ k, BaseBall V k (z k) ∨ Windows (Ball V k (z k)) ∨ Windows (fun y => Ball V k (z k) (-1-y))) :
    ∃ f : Nat → Int, IsListing f V ∧ ¬ HasMono4AP f := by
  have P : Playable V := kernel e he fun z hz => (H z hz).imp id fun ⟨k, h⟩ => ⟨k, by
    rcases h with h | h | h
    · exact playable_base h
    · exact playable_D h
    · exact playable_D' h⟩
  exact good_of_playable' P inf

end Gap
#print axioms Gap.combined
