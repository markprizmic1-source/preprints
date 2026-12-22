import DW0
open Classical
namespace ND

/-- **− stage** -/
theorem stageB {V P lt E l U n0 KC} (rq : Nat) (H : HypH V) (I : InvB V P lt E l U n0 KC) :
    ∃ P' lt' E' l' U', InvA V P' lt' E' l' U' ∧ U + 1 ≤ U' ∧
      (∀ x, V x → sg x = false → x.natAbs ≤ rq → P' x) ∧
      (∀ x, P x → P' x) ∧ (∀ x y, lt x y → lt' x y) ∧ (∀ x y, lt' x y → P y → lt x y) ∧
      (∀ x, P' x → ¬ P x → V x ∧ sg x = false) := by
  obtain ⟨n, Kf, B, hn, k1, k2, k3, k4, k5⟩ := cuts H E false (U+1+l+rq)
  have C := I.c
  have nl := I.nl
  let A : Int → Prop := fun x => V x ∧ sg x = false ∧ x.natAbs ≤ Kf x
  let Q : Int → Prop := fun x => P x ∨ A x
  -- P together with the small new elements
  let P1 : Int → Prop := fun x => P x ∨ (A x ∧ x.natAbs ≤ KC x)
  let g : Int → Nat := fun x => if x.natAbs ≤ KC x then 0 else 1
  let e : Nat → Nat → Int → Bool := fun i k r =>
    if k < n0 then !E k r else if i = 0 then E k r else if k < n then !E k r else pick P1 k r
  have he : ∀ i j k r, k < n0 → e i k r = e j k r := fun i j k r h => by simp only [e, if_pos h]
  let lB := lex (dg n0 g e)
  let lt' := extN P Q lt lB
  let U' := U + 1 + B
  let l' := n + (2*U' + 1)
  let E' : Nat → Int → Bool := fun k r => if k < n then E k r else !pick P1 k r
  have PQ : ∀ x, P x → Q x := fun x h => Or.inl h
  have QA : ∀ x, Q x → ¬ P x → A x := fun x h h' => h.resolve_left h'
  have dom' : ∀ x y, lt' x y → Q x ∧ Q y := fun x y h => ext_dom PQ h
  have mkB : ∀ x y, Q x → Q y → ¬ P y → (¬ P x → lB x y) → lt' x y := by
    intro x y qx qy hy h
    by_cases hx : P x
    · exact Or.inr (Or.inl ⟨hx, hy, qy⟩)
    · exact Or.inr (Or.inr ⟨hx, hy, qx, qy, h hx⟩)
  have g0 : ∀ {x}, x.natAbs ≤ KC x → g x = 0 := fun h => if_pos h
  have g1 : ∀ {x}, ¬ x.natAbs ≤ KC x → g x = 1 := fun h => if_neg h
  -- reading the block order
  have oLow : ∀ {k x y}, split k x y → k < n0 → (lB x y ↔ bit k x = !E k (cls k x)) := by
    intro k x y hs hk
    have := ord_tree (g := g) he hs (Or.inl hk)
    have e1 : e (g x) k (cls k x) = !E k (cls k x) := if_pos hk
    rw [e1] at this; exact this
  have oSmall : ∀ {k x y}, split k x y → n0 ≤ k → x.natAbs ≤ KC x → y.natAbs ≤ KC y →
      (lB x y ↔ bit k x = E k (cls k x)) := by
    intro k x y hs hk hx hy
    have := ord_tree (g := g) he hs (Or.inr (by rw [g0 hx, g0 hy]))
    have e1 : e (g x) k (cls k x) = E k (cls k x) := by
      rw [g0 hx]; simp only [e, if_neg (show ¬ k < n0 by omega), if_true]
    rw [e1] at this; exact this
  have oBig : ∀ {k x y}, split k x y → n0 ≤ k → k < n → ¬ x.natAbs ≤ KC x → ¬ y.natAbs ≤ KC y →
      (lB x y ↔ bit k x = !E k (cls k x)) := by
    intro k x y hs hk hkn hx hy
    have := ord_tree (g := g) he hs (Or.inr (by rw [g1 hx, g1 hy]))
    have e1 : e (g x) k (cls k x) = !E k (cls k x) := by
      rw [g1 hx]; simp only [e, if_neg (show ¬ k < n0 by omega), if_pos hkn]; simp
    rw [e1] at this; exact this
  have oDeep : ∀ {k x y}, split k x y → n ≤ k → ¬ x.natAbs ≤ KC x → ¬ y.natAbs ≤ KC y →
      (lB x y ↔ bit k x = pick P1 k (cls k x)) := by
    intro k x y hs hk hx hy
    have := ord_tree (g := g) he hs (Or.inr (by rw [g1 hx, g1 hy]))
    have e1 : e (g x) k (cls k x) = pick P1 k (cls k x) := by
      rw [g1 hx]; simp only [e, if_neg (show ¬ k < n0 by omega), if_neg (show ¬ k < n by omega)]; simp
    rw [e1] at this; exact this
  -- a large element is not followed by a small one of the same class
  have oGrp : ∀ {k x y}, split k x y → n0 ≤ k → lB x y → ¬ x.natAbs ≤ KC x → ¬ y.natAbs ≤ KC y := by
    intro k x y hs hk h hx hy
    have := (ord_grp (g := g) he hs hk (by rw [g1 hx, g0 hy]; decide)).1 h
    rw [g1 hx, g0 hy] at this; omega
  have oSB : ∀ {k x y}, split k x y → n0 ≤ k → x.natAbs ≤ KC x → ¬ y.natAbs ≤ KC y → lB x y := by
    intro k x y hs hk hx hy
    exact (ord_grp (g := g) he hs hk (by rw [g0 hx, g1 hy]; decide)).2 (by rw [g0 hx, g1 hy]; decide)
  have eL' : ∀ {k r}, k < n → E' k r = E k r := fun h => if_pos h
  have eH' : ∀ {k r}, n ≤ k → E' k r = !pick P1 k r := fun h => if_neg (by omega)
  have P1U : ∀ z, P1 z → z.natAbs ≤ U := by
    intro z hz
    rcases hz with h | h
    · exact C.bd z h
    · have := I.KU z; omega
  have pk : ∀ {k z}, n ≤ k → P1 z → pick P1 k (cls k z) = bit k z := fun hk hz =>
    pick_eq hz (fun y hy hc => sepU C.sep (by omega) (P1U _ hy) (P1U _ hz) hc)
  have small_split : ∀ {k x y}, split k x y → x.natAbs ≤ U → y.natAbs ≤ U → k < l := by
    intro k x y hs hx hy
    apply Classical.byContradiction; intro h
    have := sepU C.sep (by omega) hx hy hs.1
    subst this; have := hs.2; revert this; cases bit k x <;> simp
  have KCs : ∀ {k x y}, n0 ≤ k → cls k x = cls k y → KC x = KC y := fun hk hc => I.KCc _ _ (cls_mono hk hc)
  -- (S)
  have S : ∀ k y x, k < n → A y → V x → sg x = false → cls k x = cls k y → bit k y = E k (cls k y) →
      x.natAbs ≤ 2 * y.natAbs + U → bit k x = !bit k y → A x := by
    intro k y x hk ay vx sx hc h1 h3 h2
    refine ⟨vx, sx, k5 k x y hk hc ?_ ?_ ay.2.2 (by omega)⟩
    · show bit k y ≠ !E k (cls k y)
      rw [h1]; cases E k (cls k y) <;> simp
    · show bit k x = !E k (cls k y)
      rw [h2, h1]
  -- two elements in list order inside a new ball
  have inB : ∀ a b k, n ≤ k → lt' a b → split k a b →
      ¬ P b ∧ ¬ b.natAbs ≤ KC b ∧ bit k a = pick P1 k (cls k a) := by
    intro a b k hk hab hs
    have hb : ¬ P b := by
      intro hb
      have := ext_toP hab hb
      have := small_split hs (C.bd _ this.1) (C.bd _ hb)
      omega
    have ha' : P a ∨ a.natAbs ≤ KC a → P1 a := by
      intro h
      by_cases ha : P a
      · exact Or.inl ha
      · exact Or.inr ⟨QA a (dom' _ _ hab).1 ha, h.resolve_left ha⟩
    have hbK : ¬ b.natAbs ≤ KC b := by
      intro hbs
      have hbU : b.natAbs ≤ U := by have := I.KU b; omega
      have : P1 a := by
        apply ha'
        by_cases ha : P a
        · exact Or.inl ha
        · refine Or.inr ?_
          apply Classical.byContradiction; intro hn
          exact oGrp hs (by omega) (ext_toB hab ha).2 hn hbs
      have := small_split hs (P1U a this) hbU
      omega
    refine ⟨hb, hbK, ?_⟩
    by_cases h : P a ∨ a.natAbs ≤ KC a
    · exact (pk hk (ha' h)).symm
    · exact (oDeep hs hk (fun h' => h (Or.inr h')) hbK).1 (ext_toB hab (fun h' => h (Or.inl h'))).2
  have I1' : ∀ a b, lt' a b → lt' b (2*b-a) → V (3*b-2*a) → lt' (3*b-2*a) (2*b-a) := by
    intro a b hab hbc hd
    have hne : a ≠ b := by intro h; subst h; exact ext_irr C.irr (lex_irr _) _ hab
    obtain ⟨k, h1, h2, h3⟩ := ap_split hne
    have qa := (dom' _ _ hab).1
    have qb := (dom' _ _ hab).2
    have qc := (dom' _ _ hbc).2
    by_cases hcP : P (2*b-a)
    · have x1 := ext_toP hbc hcP
      have x2 := ext_toP hab x1.1
      have h := C.I1 a b x2.2 x1.2 hd
      exact Or.inl ⟨(C.dom _ _ h).1, hcP, h⟩
    have hcA := QA _ qc hcP
    have hcs := hcA.2.1
    have cb : cls k (2*b-a) = cls k a := h2.1.symm.trans h1.1.symm
    have cd : cls k (3*b-2*a) = cls k (2*b-a) := h3.1.symm
    by_cases hk : n ≤ k
    · exfalso
      have a1 := (inB _ _ _ hk hab h1).2.2
      have a2 := (inB _ _ _ hk hbc h2).2.2
      rw [← h1.1] at a2
      exact bx' h1.2 a1 a2
    have hk : k < n := by omega
    by_cases hdP : P (3*b-2*a)
    · exact Or.inr (Or.inl ⟨hdP, hcP, qc⟩)
    cases hds : sg (3*b-2*a) with
    | true =>
      exfalso
      rw [sg_f] at hcs
      have hds' := hds
      rw [sg_t] at hds'
      by_cases haP : P a
      · apply hdP
        exact I.I3 a _ haP (by rw [sg_f]; omega) hd hds (by omega)
      · have a1 := ext_toB hab haP
        have a2 := ext_toB hbc a1.1
        by_cases hk0 : k < n0
        · have b1 := (oLow h1 hk0).1 a1.2
          have b2 := (oLow h2 hk0).1 a2.2
          rw [← h1.1] at b2
          exact bx' h1.2 b1 b2
        · have hk0 : n0 ≤ k := by omega
          have kab := KCs hk0 h1.1
          have kac := KCs hk0 cb
          by_cases hs : a.natAbs ≤ KC a
          · have b1 := (oSmall h1 hk0 hs (by omega)).1 a1.2
            have b2 := (oSmall h2 hk0 (by omega) (by omega)).1 a2.2
            rw [← h1.1] at b2
            exact bx' h1.2 b1 b2
          · have hbs := oGrp h1 hk0 a1.2 hs
            have hcs := oGrp h2 hk0 a2.2 hbs
            have b1 := (oBig h1 hk0 hk hs hbs).1 a1.2
            have b2 := (oBig h2 hk0 hk hbs hcs).1 a2.2
            rw [← h1.1] at b2
            exact bx' h1.2 b1 b2
    | false =>
      have hdn := sg_f.1 hds
      have hcn := sg_f.1 hcs
      -- size of d
      have hsz : (3*b-2*a).natAbs ≤ 2 * (2*b-a).natAbs + U := by
        by_cases hbP : P b
        · have := C.bd b hbP; omega
        · have := sg_f.1 (QA b qb hbP).2.1; omega
      by_cases hk0 : k < n0
      · have hpb : bit k b = !E k (cls k b) := by
          by_cases hbP : P b
          · have := I.I2 a b k hk0 (ext_toP hab hbP).2 h1 hcA.1 hd hcP hdP (hcs.trans hds.symm)
            rw [hcs, h1.1] at this; exact this
          · exact (oLow h2 hk0).1 (ext_toB hbc hbP).2
        have hpc : bit k (2*b-a) = E k (cls k (2*b-a)) := by
          rw [← h2.1, h2.2, hpb]; simp
        have hdA := S k _ _ hk hcA hd hds cd hpc hsz h3.2
        refine mkB _ _ (Or.inr hdA) qc hcP (fun _ => (oLow (split_symm h3) hk0).2 ?_)
        rw [h3.2, hpc, cd]
      · have hk0 : n0 ≤ k := by omega
        have kab := KCs hk0 h1.1
        have kac := KCs hk0 cb
        have kcd := KCs hk0 cd
        -- before a small element (or in P) means small
        have smb : ∀ {x y}, split k x y → lt' x y → (P y ∨ y.natAbs ≤ KC y) → x.natAbs ≤ KC x := by
          intro x y hs hxy hy
          by_cases hx : P x
          · exact I.inK x hx
          · have := ext_toB hxy hx
            apply Classical.byContradiction; intro hn
            exact oGrp hs hk0 this.2 hn (hy.resolve_left this.1)
        by_cases hcS : (2*b-a).natAbs ≤ KC (2*b-a)
        · have hbS := smb h2 hbc (Or.inr hcS)
          have haS := smb h1 hab (Or.inr hbS)
          have hdS : (3*b-2*a).natAbs ≤ KC (3*b-2*a) := by
            apply Classical.byContradiction; intro hn
            have := I.win _ hd hds (by omega)
            omega
          have hpb : bit k b = E k (cls k b) := by
            by_cases hbP : P b
            · rw [← h1.1]; exact I.I2' a b k hk0 (ext_toP hab hbP).2 h1
            · exact (oSmall h2 hk0 hbS hcS).1 (ext_toB hbc hbP).2
          have hdA : A (3*b-2*a) := ⟨hd, hds, by have := k1 (3*b-2*a); have := I.KU (3*b-2*a); omega⟩
          refine mkB _ _ (Or.inr hdA) qc hcP (fun _ => (oSmall (split_symm h3) hk0 hdS hcS).2 ?_)
          rw [h3.2, h2.2, hpb, cd, ← h2.1]; simp
        · have hcW := I.win _ hcA.1 hcs (by omega)
          by_cases hpc : bit k (2*b-a) = E k (cls k (2*b-a))
          · have hdA := S k _ _ hk hcA hd hds cd hpc hsz h3.2
            refine mkB _ _ (Or.inr hdA) qc hcP (fun _ => ?_)
            by_cases hdS : (3*b-2*a).natAbs ≤ KC (3*b-2*a)
            · exact oSB (split_symm h3) hk0 hdS hcS
            · refine (oBig (split_symm h3) hk0 hk hdS hcS).2 ?_
              rw [h3.2, hpc, cd]
          · exfalso
            have hpb : bit k b = E k (cls k b) := by
              apply Classical.byContradiction; intro h
              apply hpc; rw [← h2.1]; exact bx h2.2 h
            have hbS : b.natAbs ≤ KC b := by
              by_cases hbP : P b
              · exact I.inK b hbP
              · apply Classical.byContradiction; intro hn
                have := (oBig h2 hk0 hk hn hcS).1 (ext_toB hbc hbP).2
                rw [hpb] at this; revert this; cases E k (cls k b) <;> simp
            have haS := smb h1 hab (Or.inr hbS)
            omega
  have F' : ∀ k a b, Q a → V b → sg b = sg a → cls k b = cls k a → 2 * b.natAbs ≤ a.natAbs →
      (k < l' → bit k a ≠ pf E' (sg a) k (cls k a) ∧ bit k b = pf E' (sg a) k (cls k a)) → Q b := by
    intro k a b qa vb hs hc hle hp
    by_cases haP : P a
    · refine Or.inl (C.F k a b haP vb hs hc hle (fun hk => ?_))
      have := hp (by omega)
      have e1 : pf E' (sg a) k (cls k a) = pf E (sg a) k (cls k a) := by unfold pf; rw [eL' (by omega)]
      rw [e1] at this; exact this
    · have aA := QA a qa haP
      by_cases hk : k < n
      · have := hp (by omega)
        have e1 : pf E' (sg a) k (cls k a) = !E k (cls k a) := by unfold pf; rw [aA.2.1, eL' hk]; rfl
        rw [e1] at this
        have h1 : bit k a = E k (cls k a) := by
          have := this.1; revert this; cases bit k a <;> cases E k (cls k a) <;> simp
        exact Or.inr (S k a b hk aA vb (hs.trans aA.2.1) hc h1 (by omega) (by rw [this.2, h1]))
      · have := k3 b a (cls_mono (by omega) hc)
        have := aA.2.2
        exact Or.inr ⟨vb, hs.trans aA.2.1, by omega⟩
  have bd' : ∀ x, Q x → x.natAbs ≤ U' := by
    intro x hx
    rcases hx with h | h
    · have := C.bd x h; omega
    · have := k2 x; have := h.2.2; omega
  have sep' : 2*U' < 2^l' := by
    have := lt2 (2*U'+1)
    have := npow_mono (show 2*U'+1 ≤ l' by omega)
    omega
  have QV : ∀ x, Q x → V x := fun x h => h.elim (C.sub x) (fun h => h.1)
  refine ⟨Q, lt', E', l', U', ⟨⟨dom', ext_irr C.irr (lex_irr _), ext_trans C.trans PQ (fun x y z h h' => lex_trans _ h h'),
    ext_total C.total (fun x y h => ord_total he h), QV, bd', sep', I1', F'⟩, ?_, ?_⟩, by omega,
    fun x vx sx h => Or.inr ⟨vx, sx, by have := k1 x; omega⟩, PQ, ?_, fun x y h hy => (ext_toP h hy).2,
    fun x h hn => ⟨(QA x h hn).1, (QA x h hn).2.1⟩⟩
  · -- I2 everywhere
    intro a b k hab h1 hc hd hcQ hdQ hcd
    obtain ⟨h2, h3⟩ := split_ap h1
    have qa := (dom' _ _ hab).1
    have qb := (dom' _ _ hab).2
    have cb : cls k (2*b-a) = cls k a := h2.1.symm.trans h1.1.symm
    -- small negative c is listed
    have cbig : sg (2*b-a) = false → ¬ (2*b-a).natAbs ≤ KC (2*b-a) := by
      intro hs h
      exact hcQ (Or.inr ⟨hc, hs, by have := k1 (2*b-a); have := I.KU (2*b-a); omega⟩)
    by_cases hbP : P b
    · have x1 := ext_toP hab hbP
      have hkl := small_split h1 (C.bd _ x1.1) (C.bd _ hbP)
      have ee : pf E' (sg (2*b-a)) k (cls k a) = pf E (sg (2*b-a)) k (cls k a) := by
        unfold pf; rw [eL' (by omega)]
      rw [ee]
      by_cases hk0 : k < n0
      · exact I.I2 a b k hk0 x1.2 h1 hc hd (fun h => hcQ (PQ _ h)) (fun h => hdQ (PQ _ h)) hcd
      · have hk0 : n0 ≤ k := by omega
        cases hcs : sg (2*b-a) with
        | true => exact I.I2' a b k hk0 x1.2 h1
        | false =>
          exfalso
          have := I.inK a x1.1
          have := I.inK b hbP
          have := KCs hk0 h1.1
          have := KCs hk0 cb
          have h := cbig hcs
          have := I.win _ hc hcs (by omega)
          omega
    have hbA := QA _ qb hbP
    have bs := hbA.2.1
    have bn := sg_f.1 bs
    by_cases hk : n ≤ k
    · have hp := inB a b k hk hab h1
      cases hcs : sg (2*b-a) with
      | true =>
        show bit k b = E' k (cls k a)
        rw [eH' hk, ← hp.2.2]; exact h1.2
      | false =>
        exfalso
        have e1 := k3 a b (cls_mono hk h1.1)
        have e2 := k3 (2*b-a) a (cls_mono hk cb)
        have h4 := hbA.2.2
        have h5 : a.natAbs ≤ Kf a := by
          by_cases haP : P a
          · have := C.bd a haP; have := k1 a; omega
          · exact (QA a qa haP).2.2
        have h6 : ¬ (2*b-a).natAbs ≤ Kf (2*b-a) := fun h => hcQ (Or.inr ⟨hc, hcs, h⟩)
        have := k4 _ hc hcs (by omega)
        omega
    have hk : k < n := by omega
    have ee : pf E' (sg (2*b-a)) k (cls k a) = pf E (sg (2*b-a)) k (cls k a) := by unfold pf; rw [eL' hk]
    rw [ee]
    cases hcs : sg (2*b-a) with
    | false =>
      show bit k b = !E k (cls k a)
      apply Classical.byContradiction; intro hne
      have hpb : bit k b = E k (cls k b) := by
        rw [← h1.1]; revert hne; cases bit k b <;> cases E k (cls k a) <;> simp
      refine hcQ (Or.inr (S k b _ hk hbA hc hcs h2.1.symm hpb ?_ h2.2))
      have cn := sg_f.1 hcs
      by_cases haP : P a
      · have := C.bd a haP; omega
      · have := sg_f.1 (QA a qa haP).2.1; omega
    | true =>
      show bit k b = E k (cls k a)
      have cp := sg_t.1 hcs
      have an : sg a = false := by rw [sg_f]; omega
      by_cases hk0 : k < n0
      · apply Classical.byContradiction; intro hne
        have hpa : bit k a = E k (cls k a) := by
          have := h1.2; revert hne this
          cases bit k a <;> cases bit k b <;> cases E k (cls k a) <;> simp
        by_cases haP : P a
        · refine hbP (C.F k a b haP hbA.1 (bs.trans an.symm) h1.1.symm (by omega) (fun _ => ?_))
          rw [an]
          show bit k a ≠ !E k (cls k a) ∧ bit k b = !E k (cls k a)
          rw [h1.2, hpa]; exact ⟨by cases E k (cls k a) <;> simp, rfl⟩
        · have := (oLow h1 hk0).1 (ext_toB hab haP).2
          rw [hpa] at this; revert this; cases E k (cls k a) <;> simp
      · have hk0 : n0 ≤ k := by omega
        have := KCs hk0 cb
        have hcK : ¬ (2*b-a).natAbs < KC (2*b-a) := fun h => hcQ (PQ _ (I.pos _ hc hcs h))
        have haK : ¬ a.natAbs ≤ KC a := by omega
        have haP : ¬ P a := fun h => haK (I.inK a h)
        have hbK := oGrp h1 hk0 (ext_toB hab haP).2 haK
        have := (oBig h1 hk0 hk haK hbK).1 (ext_toB hab haP).2
        rw [h1.2, this]; simp
  · -- I3
    intro a x qa sa vx sx h
    have haP : P a := by
      apply Classical.byContradiction; intro hn
      have := (QA a qa hn).2.1; rw [sa] at this; exact absurd this (by decide)
    have := C.bd a haP
    exact Or.inr ⟨vx, sx, by have := k1 x; omega⟩
  · intro x y h; have := C.dom _ _ h; exact Or.inl ⟨this.1, this.2, h⟩

end ND
