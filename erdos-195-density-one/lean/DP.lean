/-
  Erdos #195, session 29, agent merge-6.  Theorem D's stages are a strategy of merge-1's listing game:
  the window hypothesis (H), for V or for its mirror image under x -> -1-x, makes V playable.
-/
import Game
import DW
open Classical

namespace ND

theorem startB (V : Int → Prop) : InvB V (fun _ => False) (fun _ _ => False) (fun _ _ => true) 0 0 0 (fun _ => 0) where
  c := { dom := fun _ _ h => h.elim, irr := fun _ h => h, trans := fun _ _ _ h => h.elim, total := fun _ _ h => h.elim,
         sub := fun _ h => h.elim, bd := fun _ h => h.elim, sep := by decide, I1 := fun _ _ h => h.elim,
         F := fun _ _ _ h => h.elim }
  nl := Nat.le_refl _
  KCc := fun _ _ _ => rfl
  KU := fun _ => Nat.le_refl _
  pos := fun _ _ _ h => absurd h (Nat.not_lt_zero _)
  inK := fun _ h => h.elim
  win := fun _ _ _ h => by simpa using h
  I2 := fun _ _ _ _ h => h.elim
  I2' := fun _ _ _ _ h => h.elim
  I3 := fun _ _ h => h.elim

theorem startA (V : Int → Prop) : InvA V (fun _ => False) (fun _ _ => False) (fun _ _ => true) 0 0 where
  c := (startB V).c
  I2 := fun _ _ _ h => h.elim
  I3 := fun _ _ h => h.elim

theorem sg_iff (s : Bool) (x : Int) : sg x = s ↔ Gap.Sg s x := by
  unfold Gap.Sg sg; cases s <;> by_cases h : 0 ≤ x <;> simp [h]

theorem ext_of {V P P' : Int → Prop} {lt lt' : Int → Int → Prop} {s : Bool} {r : Nat} {E l U E' l' U'}
    (C : Core V P lt E l U) (C' : Core V P' lt' E' l' U')
    (cov : ∀ x, V x → sg x = s → x.natAbs ≤ r → P' x) (sub : ∀ x, P x → P' x)
    (mono : ∀ x y, lt x y → lt' x y) (back : ∀ x y, lt' x y → P y → lt x y)
    (new : ∀ x, P' x → ¬ P x → V x ∧ sg x = s) : Gap.ExtB V s r P lt P' lt' := by
  refine ⟨sub, ?_, ?_, ?_, ?_⟩
  · intro x hx hn
    obtain ⟨v, sx⟩ := new x hx hn
    exact ⟨v, (sg_iff s x).1 sx⟩
  · intro x hx hs hr; exact cov x hx ((sg_iff s x).2 hs) hr
  · intro x y hx hy; exact ⟨fun h => back x y h hy, mono x y⟩
  · intro x y hx hy hn
    rcases C'.total x y (sub x hx) hy (fun e => hn (e ▸ hx)) with h | h
    · exact h
    · exact absurd (C.dom _ _ (back y x h hx)).1 hn

/-- winning positions: InvA before a + batch, InvB before a − batch -/
def WD (V : Int → Prop) (s : Bool) (P : Int → Prop) (lt : Int → Int → Prop) : Prop :=
  if s = true then ∃ E l U, InvA V P lt E l U else ∃ E l U n0 KC, InvB V P lt E l U n0 KC

theorem WD_core {V s P lt} (h : WD V s P lt) : ∃ E l U, Core V P lt E l U := by
  cases s with
  | true => obtain ⟨E, l, U, I⟩ := h; exact ⟨E, l, U, I.c⟩
  | false => obtain ⟨E, l, U, _, _, I⟩ := h; exact ⟨E, l, U, I.c⟩

/-- **HypH V ⇒ V is playable.** -/
theorem playable_H (V : Int → Prop) (H : HypH V) : Gap.Playable V := by
  refine ⟨WD V, ⟨?_, ?_, ?_, ?_⟩, ?_⟩
  · intro s P lt h
    obtain ⟨E, l, U, C⟩ := WD_core h
    exact ⟨C.dom, C.irr, C.trans, C.total, U, C.bd⟩
  · intro s P lt h
    obtain ⟨E, l, U, C⟩ := WD_core h
    exact C.sub
  · intro s P lt h a b h1 h2 h3
    obtain ⟨E, l, U, C⟩ := WD_core h
    exact C.irr _ (C.trans _ _ _ h3 (C.I1 a b h1 h2 (C.sub _ (C.dom _ _ h3).2)))
  · intro s P lt h r
    cases s with
    | true =>
      obtain ⟨E, l, U, I⟩ := h
      obtain ⟨P', lt', E', l', U', n0, KC, J, _, a2, a3, a4, a5, a6⟩ := stageA r H I
      exact ⟨P', lt', ext_of I.c J.c a2 a3 a4 a5 a6, E', l', U', n0, KC, J⟩
    | false =>
      obtain ⟨E, l, U, n0, KC, I⟩ := h
      obtain ⟨P', lt', E', l', U', J, _, a2, a3, a4, a5, a6⟩ := stageB r H I
      exact ⟨P', lt', ext_of I.c J.c a2 a3 a4 a5 a6, E', l', U', J⟩
  · intro s
    cases s with
    | true => exact ⟨_, _, _, startA V⟩
    | false => exact ⟨_, _, _, _, _, startB V⟩

end ND

namespace Gap

/-- Windows for the negative elements of W: for every N there are a level n ≥ N and numbers κ i r ≥ N (i < 2^n a rank,
    r a class mod 2^n), growing by a factor 3 with i, such that W has no x < 0, x ≡ r mod 2^n, κ i r < |x| ≤ 4 κ i r. -/
def Windows (W : Int → Prop) : Prop := ∀ N : Nat, ∃ n, N ≤ n ∧ ∃ κ : Nat → Int → Nat,
  (∀ i r, i < 2^n → N ≤ κ i r) ∧ (∀ i i' r r', i < i' → i' < 2^n → 3 * κ i r ≤ κ i' r') ∧
  (∀ i x, i < 2^n → W x → x < 0 → κ i (cls n x) < x.natAbs → 4 * κ i (cls n x) < x.natAbs)

/-- Theorem D in the listing game -/
theorem playable_D {W : Int → Prop} (h : Windows W) : Playable W := by
  apply ND.playable_H
  intro N
  obtain ⟨n, hn, κ, h1, h2, h3⟩ := h N
  exact ⟨n, hn, κ, h1, h2, fun i x hi wx sx => h3 i x hi wx (ND.sg_f.1 sx)⟩

/-- the same with windows for the nonnegative elements (mirror image x ↦ −1−x) -/
theorem playable_D' {W : Int → Prop} (h : Windows (fun y => W (-1-y))) : Playable W := by
  have A := playable_affine (playable_D h) (-1) (-1) (by omega) true (by
    intro s x; unfold Sg; cases s <;> simp <;> omega) (fun x => by omega)
  exact A.mono fun x hx => ⟨-1-x, by show W (-1-(-1-x)); rw [show -1-(-1-x) = x by omega]; exact hx, by omega⟩

/-- fewer negatives: windows persist (the nonnegative part is irrelevant) -/
theorem Windows.mono {V W : Int → Prop} (h : Windows V) (hW : ∀ x, W x → x < 0 → V x) : Windows W := by
  intro N
  obtain ⟨n, hn, κ, h1, h2, h3⟩ := h N
  exact ⟨n, hn, κ, h1, h2, fun i x hi wx sx => h3 i x hi (hW x wx sx) sx⟩

end Gap
#print axioms Gap.playable_D
#print axioms Gap.playable_D'
