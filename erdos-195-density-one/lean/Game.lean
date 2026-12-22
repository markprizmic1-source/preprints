/-
  Erdős #195, session 29, agent merge-1.  The two-sign listing game: definitions, restriction, transport
  along x ↦ c·x + r, and "playable ⇒ good listing".  Core Lean 4.14.0.
-/
import GapTheorem
open Classical

namespace Gap

/-- x has sign s (true: x ≥ 0, false: x < 0) -/
def Sg (s : Bool) (x : Int) : Prop := (0 ≤ x) ↔ s = true

theorem sg_not {s x} : Sg (!s) x ↔ ¬ Sg s x := by
  unfold Sg; cases s <;> simp

/-- a finite listed set: P with a strict total order, bounded -/
structure Lin (P : Int → Prop) (lt : Int → Int → Prop) : Prop where
  dom : ∀ x y, lt x y → P x ∧ P y
  irr : ∀ x, ¬ lt x x
  trans : ∀ x y z, lt x y → lt y z → lt x z
  total : ∀ x y, P x → P y → x ≠ y → lt x y ∨ lt y x
  bdd : ∃ B : Nat, ∀ x, P x → x.natAbs ≤ B

/-- no monotone 4AP a, b, 2b−a, 3b−2a -/
def No4 (lt : Int → Int → Prop) : Prop :=
  ∀ a b, lt a b → lt b (2*b-a) → ¬ lt (2*b-a) (3*b-2*a)

/-- (P',lt') arises from (P,lt) by appending a batch of sign-s elements of V, containing every unlisted
    sign-s element x of V with |x| ≤ r -/
structure ExtB (V : Int → Prop) (s : Bool) (r : Nat) (P : Int → Prop) (lt : Int → Int → Prop)
    (P' : Int → Prop) (lt' : Int → Int → Prop) : Prop where
  sub : ∀ x, P x → P' x
  new : ∀ x, P' x → ¬ P x → V x ∧ Sg s x
  cov : ∀ x, V x → Sg s x → x.natAbs ≤ r → P' x
  keep : ∀ x y, P x → P y → (lt' x y ↔ lt x y)
  app : ∀ x y, P x → P' y → ¬ P y → lt' x y

/-- a family of winning positions: `W s P lt` = the player wins from (P,lt) when the next batch has sign s -/
structure Winning (V : Int → Prop) (W : Bool → (Int → Prop) → (Int → Int → Prop) → Prop) : Prop where
  lin : ∀ s P lt, W s P lt → Lin P lt
  sub : ∀ s P lt, W s P lt → ∀ x, P x → V x
  no4 : ∀ s P lt, W s P lt → No4 lt
  step : ∀ s P lt, W s P lt → ∀ r, ∃ P' lt', ExtB V s r P lt P' lt' ∧ W (!s) P' lt'

def emp : Int → Prop := fun _ => False
def empR : Int → Int → Prop := fun _ _ => False

/-- V is playable: the player wins from the empty position, whichever sign starts. -/
def Playable (V : Int → Prop) : Prop :=
  ∃ W, Winning V W ∧ ∀ s, W s emp empR

/-! ## Restriction -/

def res (U : Int → Prop) (P : Int → Prop) : Int → Prop := fun x => U x ∧ P x
def resR (U : Int → Prop) (lt : Int → Int → Prop) : Int → Int → Prop := fun x y => U x ∧ U y ∧ lt x y

theorem res_emp {U P : Int → Prop} (h : ∀ x, U x → ¬ P x) : res U P = emp := by
  funext x; apply propext; exact ⟨fun ⟨a, b⟩ => h x a b, fun h => h.elim⟩

theorem resR_emp {U P : Int → Prop} {lt : Int → Int → Prop} (d : ∀ x y, lt x y → P x ∧ P y)
    (h : ∀ x, U x → ¬ P x) : resR U lt = empR := by
  funext x y; apply propext; exact ⟨fun ⟨a, _, c⟩ => h x a (d x y c).1, fun h => h.elim⟩

theorem lin_res {U P lt} (h : Lin P lt) : Lin (res U P) (resR U lt) where
  dom := fun x y ⟨a, b, c⟩ => ⟨⟨a, (h.dom x y c).1⟩, ⟨b, (h.dom x y c).2⟩⟩
  irr := fun x h' => h.irr x h'.2.2
  trans := fun x y z a b => ⟨a.1, b.2.1, h.trans x y z a.2.2 b.2.2⟩
  total := fun x y a b c => (h.total x y a.2 b.2 c).imp (fun e => ⟨a.1, b.1, e⟩) (fun e => ⟨b.1, a.1, e⟩)
  bdd := let ⟨B, hB⟩ := h.bdd; ⟨B, fun x hx => hB x hx.2⟩

/-- A winning family for V with a starting position that misses U gives a strategy for U ⊆ V. -/
theorem playable_of_start {V U : Int → Prop} {W} (h : Winning V W) (hU : ∀ x, U x → V x)
    (st : ∀ s, ∃ P lt, W s P lt ∧ ∀ x, U x → ¬ P x) : Playable U := by
  refine ⟨fun s Q l => ∃ P lt, W s P lt ∧ Q = res U P ∧ l = resR U lt, ⟨?_, ?_, ?_, ?_⟩, ?_⟩
  · intro s Q l ⟨P, lt, w, e1, e2⟩; subst e1; subst e2; exact lin_res (h.lin _ _ _ w)
  · intro s Q l ⟨P, lt, w, e1, _⟩ x hx; subst e1; exact hx.1
  · intro s Q l ⟨P, lt, w, _, e2⟩ a b h1 h2 h3; subst e2
    exact h.no4 _ _ _ w a b h1.2.2 h2.2.2 h3.2.2
  · intro s Q l ⟨P, lt, w, e1, e2⟩ r
    subst e1; subst e2
    obtain ⟨P', lt', e, w'⟩ := h.step _ _ _ w r
    refine ⟨res U P', resR U lt', ⟨?_, ?_, ?_, ?_, ?_⟩, P', lt', w', rfl, rfl⟩
    · exact fun x hx => ⟨hx.1, e.sub x hx.2⟩
    · exact fun x hx hn => ⟨hx.1, (e.new x hx.2 (fun hp => hn ⟨hx.1, hp⟩)).2⟩
    · exact fun x hx hs hr => ⟨hx, e.cov x (hU x hx) hs hr⟩
    · intro x y hx hy
      exact ⟨fun ⟨a, b, c⟩ => ⟨a, b, (e.keep x y hx.2 hy.2).1 c⟩,
        fun ⟨a, b, c⟩ => ⟨a, b, (e.keep x y hx.2 hy.2).2 c⟩⟩
    · exact fun x y hx hy hn => ⟨hx.1, hy.1, e.app x y hx.2 hy.2 (fun hp => hn ⟨hy.1, hp⟩)⟩
  · intro s
    obtain ⟨P, lt, w, hP⟩ := st s
    exact ⟨P, lt, w, (res_emp hP).symm, (resR_emp (h.lin _ _ _ w).dom hP).symm⟩

theorem Playable.mono {V U : Int → Prop} (h : Playable V) (hU : ∀ x, U x → V x) : Playable U :=
  let ⟨_, w, e⟩ := h
  playable_of_start w hU fun s => ⟨emp, empR, e s, fun _ _ h => h⟩

/-! ## Transport along φ x = c x + r; `fl` says whether φ exchanges the signs -/

theorem playable_affine {V : Int → Prop} (h : Playable V) (c r : Int) (hc : c ≠ 0) (fl : Bool)
    (sg : ∀ s x, Sg s (c*x+r) ↔ Sg (xor fl s) x) (sz : ∀ x : Int, x.natAbs ≤ (c*x+r).natAbs + 1) :
    Playable (fun y => ∃ x, V x ∧ y = c*x+r) := by
  obtain ⟨W, w, e⟩ := h
  have inj : ∀ x y, c*x+r = c*y+r → x = y := by
    intro x y h
    exact Int.eq_of_mul_eq_mul_left hc (by omega)
  let im : (Int → Prop) → Int → Prop := fun P y => ∃ x, P x ∧ y = c*x+r
  let imR : (Int → Int → Prop) → Int → Int → Prop := fun l y z => ∃ x x', l x x' ∧ y = c*x+r ∧ z = c*x'+r
  have im1 : ∀ P x, im P (c*x+r) → P x := fun P x ⟨x', a, b⟩ => by rw [inj _ _ b]; exact a
  have imR1 : ∀ l x y, imR l (c*x+r) (c*y+r) → l x y := fun l x y ⟨x', y', a, b, d⟩ => by
    rw [inj _ _ b, inj _ _ d]; exact a
  refine ⟨fun s Q l => ∃ P lt, W (xor fl s) P lt ∧ Q = im P ∧ l = imR lt, ⟨?_, ?_, ?_, ?_⟩, ?_⟩
  · intro s Q l ⟨P, lt, hw, e1, e2⟩; subst e1; subst e2
    have L := w.lin _ _ _ hw
    refine ⟨?_, ?_, ?_, ?_, ?_⟩
    · intro y z ⟨x, x', a, b, d⟩
      exact ⟨⟨x, (L.dom _ _ a).1, b⟩, ⟨x', (L.dom _ _ a).2, d⟩⟩
    · intro y ⟨x, x', a, b, d⟩
      have : x = x' := inj _ _ (b.symm.trans d)
      subst this; exact L.irr _ a
    · intro y z u ⟨x, x', a, b, d⟩ ⟨x1, x2, a', b', d'⟩
      have : x' = x1 := inj _ _ (d.symm.trans b')
      subst this; exact ⟨x, x2, L.trans _ _ _ a a', b, d'⟩
    · intro y z ⟨x, a, b⟩ ⟨x', a', b'⟩ hne
      have : x ≠ x' := fun h => hne (by rw [b, b', h])
      rcases L.total x x' a a' this with h | h
      · exact Or.inl ⟨x, x', h, b, b'⟩
      · exact Or.inr ⟨x', x, h, b', b⟩
    · obtain ⟨B, hB⟩ := L.bdd
      refine ⟨c.natAbs * B + r.natAbs, ?_⟩
      intro y ⟨x, a, b⟩
      have h1 := Nat.mul_le_mul_left c.natAbs (hB x a)
      have h2 := Int.natAbs_mul c x
      omega
  · intro s Q l ⟨P, lt, hw, e1, _⟩ y hy; subst e1
    obtain ⟨x, a, b⟩ := hy; exact ⟨x, w.sub _ _ _ hw x a, b⟩
  · intro s Q l ⟨P, lt, hw, _, e2⟩ a b h1 h2 h3; subst e2
    obtain ⟨x, y, l1, e1, e2⟩ := h1
    subst e1; subst e2
    have q1 : 2*(c*y+r) - (c*x+r) = c*(2*y-x)+r := by rw [Int.mul_sub, Int.mul_left_comm]; omega
    have q2 : 3*(c*y+r) - 2*(c*x+r) = c*(3*y-2*x)+r := by
      rw [Int.mul_sub, Int.mul_left_comm c 3, Int.mul_left_comm c 2]; omega
    rw [q1] at h2 h3
    rw [q2] at h3
    exact w.no4 _ _ _ hw x y l1 (imR1 _ _ _ h2) (imR1 _ _ _ h3)
  · intro s Q l ⟨P, lt, hw, e1, e2⟩ R; subst e1; subst e2
    obtain ⟨P', lt', e, w'⟩ := w.step _ _ _ hw (R+1)
    have hx : (!(xor fl s)) = xor fl (!s) := by cases fl <;> cases s <;> rfl
    rw [hx] at w'
    refine ⟨im P', imR lt', ⟨?_, ?_, ?_, ?_, ?_⟩, P', lt', w', rfl, rfl⟩
    · exact fun y ⟨x, a, b⟩ => ⟨x, e.sub x a, b⟩
    · intro y ⟨x, a, b⟩ hn
      have := e.new x a (fun h => hn ⟨x, h, b⟩)
      exact ⟨⟨x, this.1, b⟩, by rw [b]; exact (sg s x).2 this.2⟩
    · intro y ⟨x, a, b⟩ hs hr
      rw [b] at hs hr
      exact ⟨x, e.cov x a ((sg s x).1 hs) (by have := sz x; omega), b⟩
    · intro y z ⟨x, a, b⟩ ⟨x', a', b'⟩
      subst b; subst b'
      constructor
      · intro h; exact ⟨x, x', (e.keep x x' a a').1 (imR1 _ _ _ h), rfl, rfl⟩
      · intro h; exact ⟨x, x', (e.keep x x' a a').2 (imR1 _ _ _ h), rfl, rfl⟩
    · intro y z ⟨x, a, b⟩ ⟨x', a', b'⟩ hn
      exact ⟨x, x', e.app x x' a a' (fun h => hn ⟨x', h, b'⟩), b, b'⟩
  · intro s
    refine ⟨emp, empR, e _, ?_, ?_⟩
    · funext y; apply propext; exact ⟨fun h => h.elim, fun ⟨_, h, _⟩ => h.elim⟩
    · funext y z; apply propext; exact ⟨fun h => h.elim, fun ⟨_, _, h, _⟩ => h.elim⟩

/-! ## Playable sets have good listings -/

structure Pos (W : Bool → (Int → Prop) → (Int → Int → Prop) → Prop) where
  s : Bool
  P : Int → Prop
  lt : Int → Int → Prop
  w : W s P lt

theorem good_of_playable {V : Int → Prop} (h : Playable V) (inf : ∀ L : Int, ∃ x, V x ∧ L < x) :
    ∃ f : Nat → Int, IsListing f V ∧ ¬ HasMono4AP f := by
  obtain ⟨W, w, e⟩ := h
  have ex : ∀ (n : Nat) (p : Pos W), ∃ q : Pos W, q.s = !p.s ∧ ExtB V p.s n p.P p.lt q.P q.lt := by
    intro n p
    obtain ⟨P', lt', a, b⟩ := w.step _ _ _ p.w n
    exact ⟨⟨!p.s, P', lt', b⟩, rfl, a⟩
  let q : Nat → Pos W := fun n => Nat.rec ⟨true, emp, empR, e true⟩ (fun n p => Classical.choose (ex n p)) n
  have hq : ∀ n, (q (n+1)).s = !(q n).s ∧ ExtB V (q n).s n (q n).P (q n).lt (q (n+1)).P (q (n+1)).lt :=
    fun n => Classical.choose_spec (ex n (q n))
  have L := fun n => w.lin _ _ _ (q n).w
  have Pm : ∀ m n, m ≤ n → ∀ x, (q m).P x → (q n).P x := by
    intro m n h
    induction h with
    | refl => exact fun _ h => h
    | step _ ih => exact fun x h => (hq _).2.sub x (ih x h)
  have kp : ∀ m n, m ≤ n → ∀ x y, (q m).P x → (q m).P y → ((q n).lt x y ↔ (q m).lt x y) := by
    intro m n h
    induction h with
    | refl => exact fun _ _ _ _ => Iff.rfl
    | step hs ih => exact fun x y a b =>
        ((hq _).2.keep x y (Pm _ _ hs x a) (Pm _ _ hs y b)).trans (ih x y a b)
  have lm : ∀ m n, m ≤ n → ∀ x y, (q m).lt x y → (q n).lt x y := fun m n h x y l =>
    (kp m n h x y ((L m).dom _ _ l).1 ((L m).dom _ _ l).2).2 l
  -- earlier elements come first
  have lb : ∀ m n, m ≤ n → ∀ x y, (q n).lt x y → (q m).P y → (q m).P x := by
    intro m n h
    induction h with
    | refl => exact fun x y l _ => ((L m).dom _ _ l).1
    | step hs ih =>
      rename_i k
      intro x y l hy
      have hy' := Pm _ _ hs y hy
      have hx : (q k).P x := by
        apply Classical.byContradiction; intro hn
        have := (hq k).2.app y x hy' ((L (k+1)).dom _ _ l).1 hn
        exact (L (k+1)).irr _ ((L (k+1)).trans _ _ _ l this)
      exact ih x y (((hq k).2.keep x y hx hy').1 l) hy
  have cov : ∀ x, V x → ∃ n, (q n).P x := by
    intro x hx
    by_cases hs : Sg (q x.natAbs).s x
    · exact ⟨x.natAbs+1, (hq x.natAbs).2.cov x hx hs (Nat.le_refl _)⟩
    · have : Sg (q (x.natAbs+1)).s x := by rw [(hq x.natAbs).1]; exact sg_not.2 hs
      exact ⟨x.natAbs+1+1, (hq (x.natAbs+1)).2.cov x hx this (by omega)⟩
  obtain ⟨f, h1, h2, h3⟩ := listing (X := V) (r := fun x y => ∃ n, (q n).lt x y)
    (fun x y z ⟨m, a⟩ ⟨n, b⟩ => ⟨m+n, (L (m+n)).trans _ _ _ (lm m _ (by omega) _ _ a) (lm n _ (by omega) _ _ b)⟩)
    (fun x ⟨n, a⟩ => (L n).irr x a)
    (fun x y hx hy hne => by
      obtain ⟨m, hm⟩ := cov x hx
      obtain ⟨n, hn⟩ := cov y hy
      rcases (L (m+n)).total x y (Pm m _ (by omega) _ hm) (Pm n _ (by omega) _ hn) hne with h | h
      · exact Or.inl ⟨_, h⟩
      · exact Or.inr ⟨_, h⟩)
    (fun x hx => by
      obtain ⟨m, hm⟩ := cov x hx
      obtain ⟨B, hB⟩ := (L m).bdd
      refine ⟨B, fun y ⟨n, l⟩ => ?_⟩
      have := hB y (lb m (m+n) (by omega) y x (lm n _ (by omega) _ _ l) hm)
      omega)
    inf
  have irr : ∀ x, ¬ ∃ n, (q n).lt x x := fun x ⟨n, a⟩ => (L n).irr x a
  refine ⟨f, ⟨?_, ?_⟩, ?_⟩
  · intro i j h
    rcases Nat.lt_trichotomy i j with hl | hl | hl
    · have := h2 i j hl; rw [h] at this; exact absurd this (irr _)
    · exact hl
    · have := h2 j i hl; rw [h] at this; exact absurd this (irr _)
  · intro x; exact ⟨h3 x, fun ⟨i, e⟩ => e ▸ h1 i⟩
  · intro ⟨i1, i2, i3, i4, a, d, l1, l2, l3, _, e1, e2, e3, e4⟩
    obtain ⟨n1, r1⟩ := h2 _ _ l1
    obtain ⟨n2, r2⟩ := h2 _ _ l2
    obtain ⟨n3, r3⟩ := h2 _ _ l3
    rw [e1, e2] at r1
    rw [e2, e3] at r2
    rw [e3, e4] at r3
    have a1 : a + 2*d = 2*(a+d) - a := by omega
    have a2 : a + 3*d = 3*(a+d) - 2*a := by omega
    rw [a1] at r2 r3
    rw [a2] at r3
    exact w.no4 _ _ _ (q (n1+n2+n3)).w a (a+d) (lm n1 _ (by omega) _ _ r1) (lm n2 _ (by omega) _ _ r2)
      (lm n3 _ (by omega) _ _ r3)

end Gap
