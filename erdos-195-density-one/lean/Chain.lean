/-
  Erdős #195, session 29, agent merge-1.  Chain lemma: if all side classes C_k of a 2-adic point z are playable
  for V, then V is playable.  Core Lean 4.14.0.
-/
import Game
import ThmMCor
import Mixed
open Classical

namespace Gap

section
variable (z : Nat → Int)

/-- the level-k ball around z -/
def hb (k : Nat) (x : Int) : Prop := cls k x = cls k (z k)
/-- side class C_k = ball k minus ball (k+1) -/
def Ck (k : Nat) (x : Int) : Prop := hb z k x ∧ ¬ hb z (k+1) x
/-- x equals the point z -/
def Wp (x : Int) : Prop := ∀ k, hb z k x

variable {z} (hz : Coh z)
include hz

theorem coh_le {j k : Nat} (h : j ≤ k) : cls j (z k) = cls j (z j) := by
  induction h with
  | refl => rfl
  | step hs ih => exact (cls_mono hs (hz _)).trans ih

theorem hb_mono {j k : Nat} (h : j ≤ k) {x} (hx : hb z k x) : hb z j x :=
  (cls_mono h hx).trans (coh_le hz h)

omit hz in
theorem hb_zero (x) : hb z 0 x := cls_zero _ _

theorem ck_uniq {i j x} (h1 : Ck z i x) (h2 : Ck z j x) : i = j := by
  rcases Nat.lt_trichotomy i j with h | h | h
  · exact absurd (hb_mono hz h h2.1) h1.2
  · exact h
  · exact absurd (hb_mono hz h h1.1) h2.2

theorem ck_or_w {k x} (h : hb z k x) : Wp z x ∨ ∃ j, k ≤ j ∧ Ck z j x := by
  by_cases hw : Wp z x
  · exact Or.inl hw
  right
  obtain ⟨n, hn⟩ : ∃ n, ¬ hb z n x := Classical.byContradiction fun h' =>
    hw fun k => Classical.byContradiction fun h'' => h' ⟨k, h''⟩
  obtain ⟨m, h1, _, h3⟩ := least_nat (fun n => ¬ hb z n x) n hn
  cases m with
  | zero => exact absurd (hb_zero x) h1
  | succ m =>
    refine ⟨m, ?_, Classical.byContradiction (h3 m (by omega)), h1⟩
    apply Classical.byContradiction; intro hc
    exact h1 (hb_mono hz (by omega) h)

omit hz in
theorem w_uniq {x y} (h1 : Wp z x) (h2 : Wp z y) : x = y := by
  apply Classical.byContradiction; intro hne
  have := cls_far ((h1 (x-y).natAbs).trans (h2 (x-y).natAbs).symm) hne
  omega

/-- deep balls contain no small integer except z -/
theorem deep (B : Nat) : ∃ N, ∀ k, N ≤ k → ∀ x : Int, hb z k x → x.natAbs ≤ B → Wp z x := by
  by_cases h : ∃ x : Int, x.natAbs ≤ B ∧ hb z (2*B) x ∧ ¬ Wp z x
  · obtain ⟨x, h1, h2, h3⟩ := h
    obtain ⟨n, hn⟩ : ∃ n, ¬ hb z n x := Classical.byContradiction fun h' =>
      h3 fun k => Classical.byContradiction fun h'' => h' ⟨k, h''⟩
    refine ⟨2*B + n, fun k hk y hy hb => ?_⟩
    have hy' := hb_mono hz (show 2*B ≤ k by omega) hy
    have : x = y := by
      apply Classical.byContradiction; intro hne
      have := cls_far (h2.trans hy'.symm) hne
      omega
    subst this
    exact absurd (hb_mono hz (show n ≤ k by omega) hy) hn
  · refine ⟨2*B, fun k hk y hy hb => Classical.byContradiction fun hw => h ⟨y, hb, hb_mono hz hk hy, hw⟩⟩

omit hz in
theorem max_below (f : Nat → Nat) (n : Nat) : ∃ B, ∀ k, k < n → f k ≤ B := by
  induction n with
  | zero => exact ⟨0, fun k h => by omega⟩
  | succ n ih =>
    obtain ⟨B, hB⟩ := ih
    refine ⟨B + f n, fun k h => ?_⟩
    by_cases e : k = n
    · subst e; omega
    · have := hB k (by omega); omega

end

/-- x is in the child of its node at level k that its own sign prefers; at level k the sign `pf k` prefers to
    stay near z -/
def Pr (z : Nat → Int) (pf : Nat → Bool) (k : Nat) (x : Int) : Prop :=
  Mixed.Pref (fun x => hb z (k+1) x ↔ pf k = true) x

theorem pr_iff {z pf k s x} (h : Sg s x) : Pr z pf k x ↔ (hb z (k+1) x ↔ pf k = s) := by
  unfold Pr; rw [Mixed.pref_iff]; unfold Sg at h; rw [h]
  cases s <;> cases pf k <;> by_cases hb z (k+1) x <;> simp_all

/-- invariant of the chain strategy; n = number of batches so far, β = batch number, next sign s -/
structure CInv (z : Nat → Int) (V : Int → Prop) (W : Nat → Bool → (Int → Prop) → (Int → Int → Prop) → Prop)
    (s : Bool) (P : Int → Prop) (lt : Int → Int → Prop) (β : Int → Nat) (n e : Nat) (pf : Nat → Bool) (L : Nat) :
    Prop where
  lin : Lin P lt
  sub : ∀ x, P x → V x
  ch : ∀ k, W k s (res (Ck z k) P) (resR (Ck z k) lt)
  blt : ∀ x, P x → β x < n
  par : s = true ↔ (n + e) % 2 = 0
  sgn : ∀ x, P x → (0 ≤ x ↔ (β x + e) % 2 = 0)
  mono : ∀ x y, lt x y → β x ≤ β y
  bat : ∀ x y, P x → P y → β x < β y → lt x y
  cov : ∀ x y m, V x → P y → β y < m → m < n → (0 ≤ x ↔ (m + e) % 2 = 0) → x.natAbs ≤ y.natAbs →
    P x ∧ β x ≤ m
  dom : ∀ k x y, V x → P y → hb z k x → hb z k y → (0 ≤ x ↔ 0 ≤ y) → Pr z pf k x → ¬ Pr z pf k y →
    x.natAbs ≤ 2 * y.natAbs → P x ∧ β x ≤ β y
  dom' : ∀ k x y t, V x → P y → P t → hb z k x → hb z k y → (0 ≤ x ↔ 0 ≤ y) → Pr z pf k x → ¬ Pr z pf k y →
    β t < β y → x.natAbs ≤ 2 * y.natAbs + t.natAbs → P x ∧ β x ≤ β y
  ord : ∀ k x y, P x → P y → hb z k x → hb z k y → β x = β y → Pr z pf k x → ¬ Pr z pf k y → lt x y
  far : ∀ k x, L ≤ k → V x → hb z k x → Wp z x ∨ ∀ y t, P y → P t → 2 * y.natAbs + t.natAbs < x.natAbs

theorem cinv_no4 {z V W s P lt β n e pf L} (hz : Coh z) (w : ∀ k, Winning (fun x => V x ∧ Ck z k x) (W k))
    (I : CInv z V W s P lt β n e pf L) : No4 lt := by
  intro a b h1 h2 h3
  have pa := (I.lin.dom _ _ h1).1
  have pb := (I.lin.dom _ _ h1).2
  have pc := (I.lin.dom _ _ h2).2
  have pd := (I.lin.dom _ _ h3).2
  have hne : a ≠ b := by intro h; subst h; exact I.lin.irr _ h1
  obtain ⟨k, s1, s2, s3⟩ := ap_split hne
  by_cases ha : hb z k a
  · -- the node lies on the branch of z
    have hhb : hb z k b := s1.1.symm.trans ha
    have hhc : hb z k (2*b-a) := s2.1.symm.trans hhb
    have hhd : hb z k (3*b-2*a) := s3.1.symm.trans hhc
    have key : ∀ x y, hb z k x → hb z k y → split k x y → (hb z (k+1) x ↔ ¬ hb z (k+1) y) := by
      intro x y hx hy hs
      have e : ∀ u, hb z k u → (hb z (k+1) u ↔ bit k u = bit k (z (k+1))) := fun u hu =>
        (cls_succ k u (z (k+1))).trans ⟨fun h => h.2, fun h => ⟨hu.trans (hz k).symm, h⟩⟩
      rw [e x hx, e y hy, hs.2]
      cases bit k x <;> cases bit k (z (k+1)) <;> simp
    have k1 := key _ _ ha hhb s1
    have k2 := key _ _ hhb hhc s2
    have k3 := key _ _ hhc hhd s3
    have H : Mixed.Batched (fun x => P x ∧ hb z k x) (fun x => hb z (k+1) x ↔ pf k = true) lt β e := by
      refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
      · exact fun x y l l' => I.lin.irr _ (I.lin.trans _ _ _ l l')
      · exact fun x y a b l => I.bat x y a.1 b.1 l
      · exact fun x y _ _ l => I.mono x y l
      · exact fun x a => I.sgn x a.1
      · intro x y m hx hy hm hp hs
        by_cases hmn : m < n
        · exact (I.cov x y m (I.sub x hx.1) hy.1 hm hmn (by have := I.sgn x hx.1; omega) hs).2
        · have := I.blt x hx.1; omega
      · exact fun x y hx hy h p q hs => (I.dom k x y (I.sub x hx.1) hy.1 hx.2 hy.2 h p q hs).2
      · exact fun x y t hx hy ht h p q hb hs =>
          (I.dom' k x y t (I.sub x hx.1) hy.1 ht.1 hx.2 hy.2 h p q hb hs).2
      · exact fun x y hx hy h p q => I.ord k x y hx.1 hy.1 hx.2 hy.2 h p q
    have T : ((hb z (k+1) a ↔ pf k = true) ↔ (hb z (k+1) (2*b-a) ↔ pf k = true)) ∧
        ((hb z (k+1) b ↔ pf k = true) ↔ (hb z (k+1) (3*b-2*a) ↔ pf k = true)) ∧
        ((hb z (k+1) b ↔ pf k = true) ↔ ¬ (hb z (k+1) (2*b-a) ↔ pf k = true)) := by
      rw [k1, k2, k3]
      by_cases p : pf k = true <;> by_cases q : hb z (k+1) (3*b-2*a) <;> simp [p, q]
    have := Mixed.mixed H ⟨pa, ha⟩ ⟨pb, hhb⟩ ⟨pc, hhc⟩ ⟨pd, hhd⟩ rfl (by omega : 3*b-2*a = 2*(2*b-a)-b)
      T.1 T.2.1 T.2.2 h1 h2
    exact I.lin.irr _ (I.lin.trans _ _ _ h3 this)
  · -- all four terms lie in one side class
    obtain ⟨m, m1, _, m3⟩ := least_nat (fun n => ¬ hb z n a) k ha
    cases m with
    | zero => exact m1 (hb_zero a)
    | succ j =>
      have hj : hb z j a := Classical.byContradiction (m3 j (by omega))
      have hjk : j + 1 ≤ k := by
        apply Classical.byContradiction; intro hc
        exact ha (hb_mono hz (by omega) hj)
      have tr : ∀ x, cls k x = cls k a → Ck z j x := fun x hx =>
        ⟨(cls_mono (by omega) hx).trans hj, fun h => m1 ((cls_mono hjk hx).symm.trans h)⟩
      have ca := tr a rfl
      have cb := tr b s1.1.symm
      have cc := tr (2*b-a) (s2.1.symm.trans s1.1.symm)
      have cd := tr (3*b-2*a) (s3.1.symm.trans (s2.1.symm.trans s1.1.symm))
      exact (w j).no4 _ _ _ (I.ch j) a b ⟨ca, cb, h1⟩ ⟨cb, cc, h2⟩ ⟨cc, cd, h3⟩


/-- one batch -/
theorem chain_step {z V W s P lt β n e pf L} (hz : Coh z) (w : ∀ k, Winning (fun x => V x ∧ Ck z k x) (W k))
    (st : ∀ k s, W k s emp empR) (I : CInv z V W s P lt β n e pf L) (r : Nat) :
    ∃ P' lt' β' pf' L', ExtB V s r P lt P' lt' ∧ CInv z V W (!s) P' lt' β' (n+1) e pf' L' := by
  obtain ⟨M, hM⟩ := I.lin.bdd
  -- responses of the side strategies, as functions of the request
  have ex : ∀ k ρ, ∃ (Q : Int → Prop) (l : Int → Int → Prop) (b : Nat),
      ExtB (fun x => V x ∧ Ck z k x) s ρ (res (Ck z k) P) (resR (Ck z k) lt) Q l ∧ W k (!s) Q l ∧
      ∀ x, Q x → x.natAbs ≤ b := by
    intro k ρ
    obtain ⟨Q, l, h1, h2⟩ := (w k).step _ _ _ (I.ch k) ρ
    obtain ⟨b, hb⟩ := ((w k).lin _ _ _ h2).bdd
    exact ⟨Q, l, b, h1, h2, hb⟩
  let Qf := fun k ρ => Classical.choose (ex k ρ)
  let lf := fun k ρ => Classical.choose (Classical.choose_spec (ex k ρ))
  let sz : Nat → Nat → Nat := fun k ρ => Classical.choose (Classical.choose_spec (Classical.choose_spec (ex k ρ)))
  have F : ∀ k ρ, ExtB (fun x => V x ∧ Ck z k x) s ρ (res (Ck z k) P) (resR (Ck z k) lt) (Qf k ρ) (lf k ρ) ∧
      W k (!s) (Qf k ρ) (lf k ρ) ∧ ∀ x, Qf k ρ x → x.natAbs ≤ sz k ρ := fun k ρ =>
    Classical.choose_spec (Classical.choose_spec (Classical.choose_spec (ex k ρ)))
  obtain ⟨bw, hbw⟩ : ∃ bw : Nat, ∀ x : Int, Wp z x → x.natAbs ≤ bw := by
    by_cases h : ∃ x, Wp z x
    · obtain ⟨x, hx⟩ := h; exact ⟨x.natAbs, fun y hy => by rw [w_uniq hx hy]; exact Nat.le_refl _⟩
    · exact ⟨0, fun x hx => absurd ⟨x, hx⟩ h⟩
  let base := r + 2*M + 2*bw
  -- requests: staying levels upwards, leaving levels downwards
  let R : Nat → Nat := fun k => Nat.rec base (fun k ρ => if pf k = s then ρ + 2 * sz k ρ + M else ρ) k
  have R0 : R 0 = base := rfl
  have R1 : ∀ k, R (k+1) = if pf k = s then R k + 2 * sz k (R k) + M else R k := fun k => rfl
  have Rm1 : ∀ k, R k ≤ R (k+1) := fun k => by rw [R1]; split <;> omega
  have Rm : ∀ j k, j ≤ k → R j ≤ R k := by
    intro j k h
    induction h with
    | refl => exact Nat.le_refl _
    | step _ ih => exact Nat.le_trans ih (Rm1 _)
  obtain ⟨N, hN⟩ := deep hz (R L)
  let L1 := L + N
  let pf' : Nat → Bool := fun k => if k < L then pf k else if k < L1 then !s else pf k
  have p1 : ∀ k, k < L → pf' k = pf k := fun k h => if_pos h
  have p2 : ∀ k, k < L1 → pf' k = s → k < L := by
    intro k h h'
    apply Classical.byContradiction; intro hc
    have : pf' k = !s := (if_neg hc).trans (if_pos h)
    rw [this] at h'; cases s <;> simp at h'
  let U : Nat → Nat := fun i => Nat.rec (R L)
    (fun i ρ => if pf' (L1-1-i) = s then ρ else ρ + 2 * sz (L1-1-i) ρ + M) i
  have U0 : U 0 = R L := rfl
  have U1 : ∀ i, U (i+1) = if pf' (L1-1-i) = s then U i else U i + 2 * sz (L1-1-i) (U i) + M := fun i => rfl
  have Um1 : ∀ i, U i ≤ U (i+1) := fun i => by rw [U1]; split <;> omega
  have Um : ∀ i j, i ≤ j → U i ≤ U j := by
    intro j k h
    induction h with
    | refl => exact Nat.le_refl _
    | step _ ih => exact Nat.le_trans ih (Um1 _)
  let rq : Nat → Nat := fun k => if pf' k = s then R k else U (L1-1-k)
  have rs : ∀ k, pf' k = s → rq k = R k := fun k h => if_pos h
  have rl : ∀ k, pf' k ≠ s → rq k = U (L1-1-k) := fun k h => if_neg h
  have hRL : base ≤ R L := Rm 0 L (Nat.zero_le _)
  have hU : ∀ i, R L ≤ U i := fun i => Um 0 i (Nat.zero_le _)
  have hrq : ∀ k, base ≤ rq k := by
    intro k
    by_cases h : pf' k = s
    · rw [rs k h]; exact Rm 0 k (Nat.zero_le _)
    · rw [rl k h]; exact Nat.le_trans hRL (hU _)
  let Qn := fun k => Qf k (rq k)
  let ln := fun k => lf k (rq k)
  have G := fun k => F k (rq k)
  have QC : ∀ k x, Qn k x → V x ∧ Ck z k x := fun k x h => (w k).sub _ _ _ (G k).2.1 x h
  -- the new batch
  let Nw : Int → Prop := fun x => ¬ P x ∧ ((Wp z x ∧ V x ∧ Sg s x) ∨ ∃ k, k < L1 ∧ Qn k x)
  let P' : Int → Prop := fun x => P x ∨ Nw x
  let tr : Int → Int → Prop := fun x y => ∃ k, hb z k x ∧ hb z k y ∧
    ((k < L1 ∧ Qn k x ∧ Qn k y ∧ ln k x y) ∨ (Ck z k x ∧ hb z (k+1) y ∧ pf' k ≠ s) ∨
      (hb z (k+1) x ∧ Ck z k y ∧ pf' k = s))
  let lt' : Int → Int → Prop := fun x y => (P x ∧ P y ∧ lt x y) ∨ (P x ∧ Nw y) ∨ (Nw x ∧ Nw y ∧ tr x y)
  let β' : Int → Nat := fun x => if P x then β x else n
  have b1 : ∀ x, P x → β' x = β x := fun x h => if_pos h
  have b2 : ∀ x, ¬ P x → β' x = n := fun x h => if_neg h
  have QP : ∀ k x, k < L1 → Qn k x → P' x := by
    intro k x hk hq
    by_cases h : P x
    · exact Or.inl h
    · exact Or.inr ⟨h, Or.inr ⟨k, hk, hq⟩⟩
  have PQ : ∀ k x, Ck z k x → P x → Qn k x := fun k x h hp => (G k).1.sub x ⟨h, hp⟩
  have NV : ∀ x, Nw x → V x ∧ Sg s x := by
    intro x ⟨hp, h⟩
    rcases h with h | ⟨k, _, h⟩
    · exact h.2
    · have := (G k).1.new x h (fun h' => hp h'.2)
      exact ⟨this.1.1, this.2⟩
  have NL : ∀ x, Nw x → Wp z x ∨ ∃ k, k < L1 ∧ Qn k x := fun x ⟨_, h⟩ => h.imp (fun h => h.1) id
  -- coverage
  have KW : ∀ x, V x → Sg s x → Wp z x → P' x := by
    intro x h1 h2 h3
    by_cases h : P x
    · exact Or.inl h
    · exact Or.inr ⟨h, Or.inl ⟨h3, h1, h2⟩⟩
  have KC : ∀ k x, k < L1 → V x → Sg s x → Ck z k x → x.natAbs ≤ rq k → P' x :=
    fun k x hk h1 h2 h3 h4 => QP k x hk ((G k).1.cov x ⟨h1, h3⟩ h2 h4)
  -- elements above level k0, small enough
  have KG : ∀ k0 x, V x → Sg s x → hb z k0 x → x.natAbs ≤ R L → (∀ j, k0 ≤ j → j < L1 → x.natAbs ≤ rq j) → P' x := by
    intro k0 x h1 h2 h3 h4 h5
    rcases ck_or_w hz h3 with h | ⟨j, hj, hc⟩
    · exact KW x h1 h2 h
    · by_cases hj1 : j < L1
      · exact KC j x hj1 h1 h2 hc (h5 j hj hj1)
      · exact KW x h1 h2 (hN j (by omega) x hc.1 h4)
  have KB : ∀ x, V x → Sg s x → x.natAbs ≤ base → P' x := fun x h1 h2 h3 =>
    KG 0 x h1 h2 (hb_zero x) (Nat.le_trans h3 hRL) (fun j _ _ => Nat.le_trans h3 (hrq j))
  -- domination for a new y
  have DS : ∀ k x y, Nw y → hb z k y → hb z k x → V x → Sg s x → (hb z (k+1) x ↔ pf' k = s) →
      ¬ (hb z (k+1) y ↔ pf' k = s) → x.natAbs ≤ 2 * y.natAbs + M → P' x := by
    intro k x y ny hy hx vx sx px py hxy
    by_cases hp : pf' k = s
    · have hx1 := px.2 hp
      have hy1 : ¬ hb z (k+1) y := fun h => py ⟨fun _ => hp, fun _ => h⟩
      rcases NL y ny with h | ⟨j, hj, hq⟩
      · exact absurd (h (k+1)) hy1
      · have : j = k := ck_uniq hz (QC j y hq).2 ⟨hy, hy1⟩
        subst this
        have hjL := p2 j hj hp
        have hs := (G j).2.2 y hq
        rw [rs j hp] at hs
        have hr := R1 j
        rw [if_pos ((p1 j hjL).symm.trans hp)] at hr
        have hr2 := Rm (j+1) L hjL
        refine KG (j+1) x vx sx hx1 (by omega) ?_
        intro i hi hi1
        by_cases hpi : pf' i = s
        · rw [rs i hpi]; have := Rm (j+1) i hi; omega
        · rw [rl i hpi]; have := hU (L1-1-i); omega
    · have hx1 : ¬ hb z (k+1) x := fun h => hp (px.1 h)
      have hy1 : hb z (k+1) y := Classical.byContradiction fun h => py ⟨fun h' => absurd h' h, fun h' => absurd h' hp⟩
      rcases NL y ny with h | ⟨j, hj, hq⟩
      · have := hbw y h
        exact KB x vx sx (by show _ ≤ r + 2*M + 2*bw; omega)
      · have cj := (QC j y hq).2
        have hkj : k + 1 ≤ j := by
          apply Classical.byContradiction; intro hc
          exact cj.2 (hb_mono hz (by omega) hy1)
        have hs := (G j).2.2 y hq
        refine KC k x (by omega) vx sx ⟨hx, hx1⟩ ?_
        rw [rl k hp]
        by_cases hpj : pf' j = s
        · have hjL := p2 j hj hpj
          rw [rs j hpj] at hs
          have hr := R1 j
          rw [if_pos ((p1 j hjL).symm.trans hpj)] at hr
          have := Rm (j+1) L hjL
          have := hU (L1-1-k)
          omega
        · rw [rl j hpj] at hs
          have hu := U1 (L1-1-j)
          have hjj : L1-1-(L1-1-j) = j := by omega
          rw [hjj, if_neg hpj] at hu
          have := Um (L1-1-j+1) (L1-1-k) (by omega)
          omega
  -- side classes of the new list
  have chP : ∀ k, k < L1 → res (Ck z k) P' = Qn k := by
    intro k hk; funext x; apply propext
    constructor
    · intro ⟨hc, h⟩
      rcases h with h | h
      · exact PQ k x hc h
      · rcases NL x h with h | ⟨j, _, hq⟩
        · exact absurd (h (k+1)) hc.2
        · have : j = k := ck_uniq hz (QC j x hq).2 hc
          subst this; exact hq
    · intro h; exact ⟨(QC k x h).2, QP k x hk h⟩
  have cLin := fun k => (w k).lin _ _ _ (G k).2.1
  have trk : ∀ k x y, Ck z k x → Ck z k y → tr x y → Qn k x ∧ Qn k y ∧ ln k x y := by
    intro k x y cx cy ⟨j, hx, hy, h⟩
    rcases h with ⟨_, q1, q2, h⟩ | ⟨c1, h2, _⟩ | ⟨h2, c1, _⟩
    · have : j = k := ck_uniq hz (QC j x q1).2 cx
      subst this; exact ⟨q1, q2, h⟩
    · have : j = k := ck_uniq hz c1 cx
      subst this; exact absurd h2 cy.2
    · have : j = k := ck_uniq hz c1 cy
      subst this; exact absurd h2 cx.2
  have chL : ∀ k, k < L1 → resR (Ck z k) lt' = ln k := by
    intro k hk; funext x y; apply propext
    constructor
    · intro ⟨cx, cy, h⟩
      rcases h with ⟨px, py, h⟩ | ⟨px, ny⟩ | ⟨nx, ny, h⟩
      · exact ((G k).1.keep x y ⟨cx, px⟩ ⟨cy, py⟩).2 ⟨cx, cy, h⟩
      · have : Qn k y := by rw [← chP k hk]; exact ⟨cy, Or.inr ny⟩
        exact (G k).1.app x y ⟨cx, px⟩ this (fun h => ny.1 h.2)
      · exact (trk k x y cx cy h).2.2
    · intro h
      have q := (cLin k).dom _ _ h
      have cx := (QC k x q.1).2
      have cy := (QC k y q.2).2
      refine ⟨cx, cy, ?_⟩
      by_cases px : P x
      · by_cases py : P y
        · exact Or.inl ⟨px, py, (((G k).1.keep x y ⟨cx, px⟩ ⟨cy, py⟩).1 h).2.2⟩
        · exact Or.inr (Or.inl ⟨px, py, Or.inr ⟨k, hk, q.2⟩⟩)
      · by_cases py : P y
        · have := (G k).1.app y x ⟨cy, py⟩ q.1 (fun h => px h.2)
          exact absurd ((cLin k).trans _ _ _ h this) ((cLin k).irr _)
        · exact Or.inr (Or.inr ⟨⟨px, Or.inr ⟨k, hk, q.1⟩⟩, ⟨py, Or.inr ⟨k, hk, q.2⟩⟩,
            ⟨k, cx.1, cy.1, Or.inl ⟨hk, q.1, q.2, h⟩⟩⟩)
  have farC : ∀ k x, L1 ≤ k → Ck z k x → ¬ P' x := by
    intro k x hk hc h
    rcases h with h | h
    · rcases I.far k x (by omega) (I.sub x h) hc.1 with h' | h'
      · exact hc.2 (h' _)
      · have := h' x x h h; omega
    · rcases NL x h with h | ⟨j, hj, hq⟩
      · exact hc.2 (h _)
      · have := ck_uniq hz (QC j x hq).2 hc; omega
  -- linear order
  have trT : ∀ x y u, tr x y → tr y u → tr x u := by
    intro x y u ⟨k, x1, y1, h⟩ ⟨j, y2, u2, h'⟩
    rcases Nat.lt_trichotomy k j with hl | he | hl
    · have y3 := hb_mono hz hl y2
      have u3 := hb_mono hz hl u2
      refine ⟨k, x1, hb_mono hz (by omega) u2, ?_⟩
      rcases h with h | h | h
      · exact absurd y3 (QC k y h.2.2.1).2.2
      · exact Or.inr (Or.inl ⟨h.1, u3, h.2.2⟩)
      · exact absurd y3 h.2.1.2
    · subst he
      refine ⟨k, x1, u2, ?_⟩
      rcases h with h | h | h
      · rcases h' with h' | h' | h'
        · exact Or.inl ⟨h.1, h.2.1, h'.2.2.1, (cLin k).trans _ _ _ h.2.2.2 h'.2.2.2⟩
        · exact Or.inr (Or.inl ⟨(QC k x h.2.1).2, h'.2⟩)
        · exact absurd h'.1 (QC k y h.2.2.1).2.2
      · rcases h' with h' | h' | h'
        · exact absurd h.2.1 (QC k y h'.2.1).2.2
        · exact absurd h.2.1 h'.1.2
        · exact absurd h'.2.2 h.2.2
      · rcases h' with h' | h' | h'
        · exact Or.inr (Or.inr ⟨h.1, (QC k u h'.2.2.1).2, h.2.2⟩)
        · exact absurd h.2.2 h'.2.2
        · exact absurd h'.1 h.2.1.2
    · have y3 := hb_mono hz hl y1
      have x3 := hb_mono hz hl x1
      refine ⟨j, hb_mono hz (by omega) x1, u2, ?_⟩
      rcases h' with h' | h' | h'
      · exact absurd y3 (QC j y h'.2.1).2.2
      · exact absurd y3 h'.1.2
      · exact Or.inr (Or.inr ⟨x3, h'.2⟩)
  have trI : ∀ x, ¬ tr x x := by
    intro x ⟨k, _, _, h⟩
    rcases h with h | h | h
    · exact (cLin k).irr _ h.2.2.2
    · exact h.1.2 h.2.1
    · exact h.2.1.2 h.1
  have trTot : ∀ x y, Nw x → Nw y → x ≠ y → tr x y ∨ tr y x := by
    intro x y nx ny hne
    have aux : ∀ k x y, Ck z k x → hb z (k+1) y → tr x y ∨ tr y x := by
      intro k x y cx hy
      have hy' := hb_mono hz (Nat.le_succ k) hy
      by_cases hp : pf' k = s
      · exact Or.inr ⟨k, hy', cx.1, Or.inr (Or.inr ⟨hy, cx, hp⟩)⟩
      · exact Or.inl ⟨k, cx.1, hy', Or.inr (Or.inl ⟨cx, hy, hp⟩)⟩
    rcases NL x nx with h1 | ⟨i, hi, q1⟩
    · rcases NL y ny with h2 | ⟨j, hj, q2⟩
      · exact absurd (w_uniq h1 h2) hne
      · exact (aux j y x (QC j y q2).2 (h1 _)).symm
    · have ci := (QC i x q1).2
      rcases NL y ny with h2 | ⟨j, hj, q2⟩
      · exact aux i x y ci (h2 _)
      · have cj := (QC j y q2).2
        rcases Nat.lt_trichotomy i j with h | h | h
        · exact aux i x y ci (hb_mono hz h cj.1)
        · subst h
          rcases (cLin i).total x y q1 q2 hne with h | h
          · exact Or.inl ⟨i, ci.1, cj.1, Or.inl ⟨hi, q1, q2, h⟩⟩
          · exact Or.inr ⟨i, cj.1, ci.1, Or.inl ⟨hi, q2, q1, h⟩⟩
        · exact (aux j y x cj (hb_mono hz h ci.1)).symm
  obtain ⟨B', hB'⟩ : ∃ B' : Nat, ∀ x, P' x → x.natAbs ≤ B' := by
    obtain ⟨B, hB⟩ := max_below (fun k => sz k (rq k)) L1
    refine ⟨M + bw + B, fun x hx => ?_⟩
    rcases hx with h | h
    · have := hM x h; omega
    · rcases NL x h with h | ⟨k, hk, q⟩
      · have := hbw x h; omega
      · have := (G k).2.2 x q
        have := hB k hk
        simp only [] at this
        omega
  have lin' : Lin P' lt' := by
    refine ⟨?_, ?_, ?_, ?_, B', hB'⟩
    · intro x y h
      rcases h with h | h | h
      · exact ⟨Or.inl h.1, Or.inl h.2.1⟩
      · exact ⟨Or.inl h.1, Or.inr h.2⟩
      · exact ⟨Or.inr h.1, Or.inr h.2.1⟩
    · intro x h
      rcases h with h | h | h
      · exact I.lin.irr _ h.2.2
      · exact h.2.1 h.1
      · exact trI _ h.2.2
    · intro x y u h h'
      rcases h with h | h | h
      · rcases h' with h' | h' | h'
        · exact Or.inl ⟨h.1, h'.2.1, I.lin.trans _ _ _ h.2.2 h'.2.2⟩
        · exact Or.inr (Or.inl ⟨h.1, h'.2⟩)
        · exact absurd h.2.1 h'.1.1
      · rcases h' with h' | h' | h'
        · exact absurd h'.1 h.2.1
        · exact absurd h'.1 h.2.1
        · exact Or.inr (Or.inl ⟨h.1, h'.2.1⟩)
      · rcases h' with h' | h' | h'
        · exact absurd h'.1 h.2.1.1
        · exact absurd h'.1 h.2.1.1
        · exact Or.inr (Or.inr ⟨h.1, h'.2.1, trT _ _ _ h.2.2 h'.2.2⟩)
    · intro x y hx hy hne
      rcases hx with hx | hx
      · rcases hy with hy | hy
        · exact (I.lin.total x y hx hy hne).imp (fun h => Or.inl ⟨hx, hy, h⟩) (fun h => Or.inl ⟨hy, hx, h⟩)
        · exact Or.inl (Or.inr (Or.inl ⟨hx, hy⟩))
      · rcases hy with hy | hy
        · exact Or.inr (Or.inr (Or.inl ⟨hy, hx⟩))
        · exact (trTot x y hx hy hne).imp (fun h => Or.inr (Or.inr ⟨hx, hy, h⟩)) (fun h => Or.inr (Or.inr ⟨hy, hx, h⟩))
  have V' : ∀ x, P' x → V x := fun x h => h.elim (I.sub x) (fun h => (NV x h).1)
  have bn : ∀ x, P' x → β' x < n → P x := by
    intro x _ hb
    apply Classical.byContradiction; intro hn
    rw [b2 x hn] at hb; omega
  have ble : ∀ x, P' x → β' x ≤ n := by
    intro x _
    by_cases h : P x
    · rw [b1 x h]; exact Nat.le_of_lt (I.blt x h)
    · rw [b2 x h]; exact Nat.le_refl _
  have sgS : ∀ x : Int, (0 ≤ x ↔ (n + e) % 2 = 0) ↔ Sg s x := by
    intro x; unfold Sg; rw [I.par]
  have prS : ∀ k x, Sg s x → (Pr z pf' k x ↔ (hb z (k+1) x ↔ pf' k = s)) := fun k x h => pr_iff h
  -- preferences seen by old elements: unchanged below L, irrelevant above
  have oldD : ∀ k x y t, V x → P y → P t → hb z k x → hb z k y → Pr z pf' k x → ¬ Pr z pf' k y →
      (0 ≤ x ↔ 0 ≤ y) → x.natAbs ≤ 2 * y.natAbs + t.natAbs → k < L := by
    intro k x y t vx hy ht hx1 hy1 px py ss hs
    apply Classical.byContradiction; intro hc
    rcases I.far k x (by omega) vx hx1 with h | h
    · rcases I.far k y (by omega) (I.sub y hy) hy1 with h' | h'
      · have := w_uniq h h'; subst this; exact py px
      · have := h' y y hy hy; omega
    · have := h y t hy ht; omega
  have prO : ∀ k x, k < L → (Pr z pf' k x ↔ Pr z pf k x) := by
    intro k x h; unfold Pr; rw [p1 k h]
  have newD : ∀ k x y, V x → P' y → ¬ P y → hb z k x → hb z k y → (0 ≤ x ↔ 0 ≤ y) → Pr z pf' k x →
      ¬ Pr z pf' k y → x.natAbs ≤ 2 * y.natAbs + M → P' x ∧ β' x ≤ β' y := by
    intro k x y vx hy hny hx1 hy1 ss px py hs
    have ny : Nw y := hy.resolve_left hny
    have sy := (NV y ny).2
    have sx : Sg s x := by unfold Sg at *; rw [ss]; exact sy
    have := DS k x y ny hy1 hx1 vx sx ((prS k x sx).1 px) (fun h => py ((prS k y sy).2 h)) hs
    exact ⟨this, by rw [b2 y hny]; exact ble x this⟩
  obtain ⟨N2, hN2⟩ := deep hz (3*B')
  refine ⟨P', lt', β', pf', L1 + N2, ⟨fun x h => Or.inl h, ?_, ?_, ?_, ?_⟩, ⟨lin', V', ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩⟩
  · intro x h hn; exact NV x (h.resolve_left hn)
  · intro x h1 h2 h3; exact KB x h1 h2 (by show _ ≤ r + 2*M + 2*bw; omega)
  · intro x y hx hy
    constructor
    · intro h
      rcases h with h | h | h
      · exact h.2.2
      · exact absurd hy h.2.1
      · exact absurd hx h.1.1
    · exact fun h => Or.inl ⟨hx, hy, h⟩
  · intro x y hx hy hn; exact Or.inr (Or.inl ⟨hx, hy.resolve_left hn⟩)
  · -- children
    intro k
    by_cases hk : k < L1
    · rw [chP k hk, chL k hk]; exact (G k).2.1
    · have h := fun x (hc : Ck z k x) => farC k x (by omega) hc
      rw [res_emp h, resR_emp lin'.dom h]; exact st k _
  · intro x h; have := ble x h; omega
  · have := I.par
    cases s <;> simp at this ⊢ <;> omega
  · intro x h
    by_cases hp : P x
    · rw [b1 x hp]; exact I.sgn x hp
    · rw [b2 x hp]; exact (sgS x).2 (NV x (h.resolve_left hp)).2
  · intro x y h
    rcases h with h | h | h
    · rw [b1 x h.1, b1 y h.2.1]; exact I.mono x y h.2.2
    · rw [b2 y h.2.1]; exact ble x (Or.inl h.1)
    · rw [b2 x h.1.1, b2 y h.2.1.1]; exact Nat.le_refl _
  · intro x y hx hy h
    have px : P x := bn x hx (by have := ble y hy; omega)
    by_cases py : P y
    · rw [b1 x px, b1 y py] at h; exact Or.inl ⟨px, py, I.bat x y px py h⟩
    · exact Or.inr (Or.inl ⟨px, hy.resolve_left py⟩)
  · -- cov
    intro x y m vx hy h1 h2 h3 h4
    have py : P y := bn y hy (by omega)
    rw [b1 y py] at h1
    by_cases hm : m < n
    · have := I.cov x y m vx py h1 hm h3 h4
      exact ⟨Or.inl this.1, by rw [b1 x this.1]; exact this.2⟩
    · have : m = n := by omega
      subst this
      have := KB x vx ((sgS x).1 h3) (by have := hM y py; show _ ≤ r + 2*M + 2*bw; omega)
      exact ⟨this, ble x this⟩
  · -- dom
    intro k x y vx hy hx1 hy1 ss px py hs
    by_cases hp : P y
    · have hk := oldD k x y y vx hp hp hx1 hy1 px py ss (by omega)
      have := I.dom k x y vx hp hx1 hy1 ss ((prO k x hk).1 px) (fun h => py ((prO k y hk).2 h)) hs
      exact ⟨Or.inl this.1, by rw [b1 x this.1, b1 y hp]; exact this.2⟩
    · exact newD k x y vx hy hp hx1 hy1 ss px py (by omega)
  · -- dom'
    intro k x y t vx hy ht hx1 hy1 ss px py hb hs
    have pt : P t := bn t ht (by have := ble y hy; omega)
    by_cases hp : P y
    · have hk := oldD k x y t vx hp pt hx1 hy1 px py ss hs
      rw [b1 t pt, b1 y hp] at hb
      have := I.dom' k x y t vx hp pt hx1 hy1 ss ((prO k x hk).1 px) (fun h => py ((prO k y hk).2 h)) hb hs
      exact ⟨Or.inl this.1, by rw [b1 x this.1, b1 y hp]; exact this.2⟩
    · exact newD k x y vx hy hp hx1 hy1 ss px py (by have := hM t pt; omega)
  · -- ord
    intro k x y hx hy hx1 hy1 hbe px py
    by_cases hp : P x
    · have hq : P y := by
        apply Classical.byContradiction; intro hn
        rw [b1 x hp, b2 y hn] at hbe; have := I.blt x hp; omega
      rw [b1 x hp, b1 y hq] at hbe
      by_cases hk : k < L
      · exact Or.inl ⟨hp, hq, I.ord k x y hp hq hx1 hy1 hbe ((prO k x hk).1 px) (fun h => py ((prO k y hk).2 h))⟩
      · exfalso
        rcases I.far k x (by omega) (I.sub x hp) hx1 with h | h
        · rcases I.far k y (by omega) (I.sub y hq) hy1 with h' | h'
          · have := w_uniq h h'; subst this; exact py px
          · have := h' y y hq hq; omega
        · have := h x x hp hp; omega
    · have hq : ¬ P y := by
        intro hq; rw [b2 x hp, b1 y hq] at hbe; have := I.blt y hq; omega
      have nx := hx.resolve_left hp
      have ny := hy.resolve_left hq
      have a := (prS k x (NV x nx).2).1 px
      have b : ¬ (hb z (k+1) y ↔ pf' k = s) := fun h => py ((prS k y (NV y ny).2).2 h)
      refine Or.inr (Or.inr ⟨nx, ny, k, hx1, hy1, ?_⟩)
      by_cases hs : pf' k = s
      · exact Or.inr (Or.inr ⟨a.2 hs, ⟨hy1, fun h => b ⟨fun _ => hs, fun _ => h⟩⟩, hs⟩)
      · refine Or.inr (Or.inl ⟨⟨hx1, fun h => hs (a.1 h)⟩, ?_, hs⟩)
        exact Classical.byContradiction fun h => b ⟨fun h' => absurd h' h, fun h' => absurd h' hs⟩
  · -- far
    intro k x hk vx hx1
    by_cases h : x.natAbs ≤ 3*B'
    · exact Or.inl (hN2 k (by omega) x hx1 h)
    · right; intro y t hy ht
      have := hB' y hy; have := hB' t ht; omega

/-- **Chain lemma.** -/
theorem chain {z : Nat → Int} {V : Int → Prop} (hz : Coh z) (h : ∀ k, Playable (fun x => V x ∧ Ck z k x)) :
    Playable V := by
  let W := fun k => Classical.choose (h k)
  have w : ∀ k, Winning (fun x => V x ∧ Ck z k x) (W k) := fun k => (Classical.choose_spec (h k)).1
  have st : ∀ k s, W k s emp empR := fun k => (Classical.choose_spec (h k)).2
  refine ⟨fun s P lt => ∃ β n e pf L, CInv z V W s P lt β n e pf L, ⟨?_, ?_, ?_, ?_⟩, ?_⟩
  · intro s P lt ⟨_, _, _, _, _, I⟩; exact I.lin
  · intro s P lt ⟨_, _, _, _, _, I⟩; exact I.sub
  · intro s P lt ⟨_, _, _, _, _, I⟩; exact cinv_no4 hz w I
  · intro s P lt ⟨β, n, e, pf, L, I⟩ r
    obtain ⟨P', lt', β', pf', L', h1, h2⟩ := chain_step hz w st I r
    exact ⟨P', lt', h1, β', n+1, e, pf', L', h2⟩
  · intro s
    refine ⟨fun _ => 0, 0, if s = true then 0 else 1, fun _ => true, 0, ?_⟩
    constructor
    · exact ⟨fun _ _ h => h.elim, fun _ h => h, fun _ _ _ h => h.elim, fun _ _ h => h.elim, 0, fun _ h => h.elim⟩
    · exact fun _ h => h.elim
    · intro k
      rw [show res (Ck z k) emp = emp from res_emp (P := emp) (fun _ _ h => h),
        show resR (Ck z k) empR = empR from resR_emp (P := emp) (fun _ _ h => h.elim) (fun _ _ h => h)]
      exact st k s
    · exact fun _ h => h.elim
    · cases s <;> simp
    · exact fun _ h => h.elim
    · exact fun _ _ h => h.elim
    · exact fun _ _ h => h.elim
    · exact fun _ _ _ _ h => h.elim
    · exact fun _ _ _ _ h => h.elim
    · exact fun _ _ _ _ _ h => h.elim
    · exact fun _ _ _ h => h.elim
    · exact fun _ _ _ _ _ => Or.inr fun _ _ h => h.elim

/-- **Glue lemma.** -/
theorem glue {V : Int → Prop} (k : Nat) (c : Int) (h1 : Playable (fun x => V x ∧ cls (k+1) x = cls (k+1) c))
    (h2 : Playable (fun x => V x ∧ cls (k+1) x ≠ cls (k+1) c)) : Playable V := by
  refine chain (z := fun _ => c) (fun _ => rfl) fun j => ?_
  by_cases hj : j ≤ k
  · refine h2.mono fun x ⟨vx, cx⟩ => ⟨vx, fun h => cx.2 (cls_mono (by omega) h)⟩
  · refine h1.mono fun x ⟨vx, cx⟩ => ⟨vx, cls_mono (by omega) cx.1⟩

end Gap
#print axioms Gap.chain
#print axioms Gap.glue
