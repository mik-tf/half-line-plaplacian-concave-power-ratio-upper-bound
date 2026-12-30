import Mathlib.MeasureTheory.Integral.Bochner.Basic
import Mathlib.MeasureTheory.Integral.Bochner.Set
import Mathlib.MeasureTheory.Measure.Lebesgue.Basic
import Mathlib.Analysis.Convex.Function
import Mathlib.Analysis.Calculus.Deriv.Basic
import Mathlib.Analysis.Calculus.Deriv.Slope
import Mathlib.Tactic

namespace HalfLineConcave

open MeasureTheory Set Filter Topology

private lemma chord_interior_le
    {Gfun : ℝ → ℝ} (hGconc : ConcaveOn ℝ (Ici (0 : ℝ)) Gfun)
    {ya yb y : ℝ} (hya : 0 ≤ ya) (hyab : ya < yb) (hy1 : ya ≤ y) (hy2 : y ≤ yb) :
    let s := (Gfun yb - Gfun ya) / (yb - ya)
    let d := Gfun ya - s * ya
    s * y + d ≤ Gfun y := by
  intro s d
  have hsub : 0 < yb - ya := sub_pos.mpr hyab
  set a : ℝ := (yb - y) / (yb - ya)
  set b : ℝ := (y - ya) / (yb - ya)
  have ha0 : 0 ≤ a := div_nonneg (sub_nonneg.mpr hy2) hsub.le
  have hb0 : 0 ≤ b := div_nonneg (sub_nonneg.mpr hy1) hsub.le
  have hab : a + b = 1 := by
    dsimp [a, b]
    field_simp [hsub.ne']
    ring
  have hyb : 0 ≤ yb := hya.trans hyab.le
  have hconv := hGconc.2 (mem_Ici.mpr hya) (mem_Ici.mpr hyb) ha0 hb0 hab
  simp only [smul_eq_mul] at hconv
  have hpt : a * ya + b * yb = y := by
    dsimp [a, b]
    field_simp [hsub.ne']
    ring
  have hval : a * Gfun ya + b * Gfun yb = s * y + d := by
    dsimp [a, b, s, d]
    field_simp [hsub.ne']
    ring
  rw [hpt, hval] at hconv
  exact hconv

private lemma chord_left_ge
    {Gfun : ℝ → ℝ} (hGconc : ConcaveOn ℝ (Ici (0 : ℝ)) Gfun)
    {ya yb y : ℝ} (hy : 0 ≤ y) (hya : y ≤ ya) (hyab : ya < yb) :
    let s := (Gfun yb - Gfun ya) / (yb - ya)
    let d := Gfun ya - s * ya
    Gfun y ≤ s * y + d := by
  intro s d
  rcases eq_or_lt_of_le hya with rfl | hy_lt
  · dsimp [s, d]
    linarith
  have hsub_yb : 0 < yb - y := sub_pos.mpr (hy_lt.trans hyab)
  have hsub_ab : 0 < yb - ya := sub_pos.mpr hyab
  set a : ℝ := (yb - ya) / (yb - y)
  set b : ℝ := (ya - y) / (yb - y)
  have ha0 : 0 ≤ a := div_nonneg hsub_ab.le hsub_yb.le
  have ha_pos : 0 < a := div_pos hsub_ab hsub_yb
  have hb0 : 0 ≤ b := div_nonneg (sub_nonneg.mpr hy_lt.le) hsub_yb.le
  have hab : a + b = 1 := by
    dsimp [a, b]
    field_simp [hsub_yb.ne']
    ring
  have hyb : 0 ≤ yb := hy.trans (hy_lt.trans hyab).le
  have hconv := hGconc.2 (mem_Ici.mpr hy) (mem_Ici.mpr hyb) ha0 hb0 hab
  simp only [smul_eq_mul] at hconv
  have hpt : a * y + b * yb = ya := by
    dsimp [a, b]
    field_simp [hsub_yb.ne']
    ring
  rw [hpt] at hconv
  have hlin : a * (s * y + d) + b * Gfun yb = Gfun ya := by
    dsimp [a, b, s, d]
    field_simp [hsub_yb.ne', hsub_ab.ne']
    ring
  nlinarith

private lemma chord_right_ge
    {Gfun : ℝ → ℝ} (hGconc : ConcaveOn ℝ (Ici (0 : ℝ)) Gfun)
    {ya yb y : ℝ} (hya : 0 ≤ ya) (hyab : ya < yb) (hyb : yb ≤ y) :
    let s := (Gfun yb - Gfun ya) / (yb - ya)
    let d := Gfun ya - s * ya
    Gfun y ≤ s * y + d := by
  intro s d
  rcases eq_or_lt_of_le hyb with rfl | hb_lt
  · dsimp [s, d]
    have hsub : 0 < yb - ya := sub_pos.mpr hyab
    field_simp [hsub.ne']
    ring_nf
    exact le_rfl
  have hsub_ya : 0 < y - ya := sub_pos.mpr (hyab.trans hb_lt)
  have hsub_ab : 0 < yb - ya := sub_pos.mpr hyab
  set a : ℝ := (y - yb) / (y - ya)
  set b : ℝ := (yb - ya) / (y - ya)
  have ha0 : 0 ≤ a := div_nonneg (sub_nonneg.mpr hb_lt.le) hsub_ya.le
  have hb0 : 0 ≤ b := div_nonneg hsub_ab.le hsub_ya.le
  have hb_pos : 0 < b := div_pos hsub_ab hsub_ya
  have hab : a + b = 1 := by
    dsimp [a, b]
    field_simp [hsub_ya.ne']
    ring
  have hy0 : 0 ≤ y := hya.trans (hyab.trans hb_lt).le
  have hconv := hGconc.2 (mem_Ici.mpr hya) (mem_Ici.mpr hy0) ha0 hb0 hab
  simp only [smul_eq_mul] at hconv
  have hpt : a * ya + b * y = yb := by
    dsimp [a, b]
    field_simp [hsub_ya.ne']
    ring
  rw [hpt] at hconv
  have hlin : a * Gfun ya + b * (s * y + d) = Gfun yb := by
    dsimp [a, b, s, d]
    field_simp [hsub_ya.ne', hsub_ab.ne']
    ring
  nlinarith

/-- Concave chord moment inequality on a measure space. -/
theorem concave_moment_strict
    {α : Type*} [MeasurableSpace α] (μ : Measure α)
    (G h F : α → ℝ) (Gfun : ℝ → ℝ)
    (hGdef : ∀ x, G x = Gfun (h x))
    (h0 : ∀ x, 0 ≤ h x)
    (hG0 : Gfun 0 = 0)
    (hGnonneg : ∀ y ∈ Ici (0 : ℝ), 0 ≤ Gfun y)
    (hGmono : MonotoneOn Gfun (Ici (0 : ℝ)))
    (hGconc : ConcaveOn ℝ (Ici (0 : ℝ)) Gfun)
    (ya yb : ℝ) (hya : 0 ≤ ya) (hyab : ya < yb)
    (hFint : Integrable F μ)
    (hhFint : Integrable (fun x => h x * F x) μ)
    (hGFint : Integrable (fun x => G x * F x) μ)
    (hFneg : (∫ x, F x ∂μ) < 0)
    (hhFnonpos : (∫ x, h x * F x ∂μ) ≤ 0)
    (hF_in : ∀ x, ya ≤ h x → h x ≤ yb → F x ≤ 0)
    (hF_left : ∀ x, h x ≤ ya → 0 ≤ F x)
    (hF_right : ∀ x, yb ≤ h x → 0 ≤ F x)
    (hstrict :
      let s := (Gfun yb - Gfun ya) / (yb - ya)
      let d := Gfun ya - s * ya
      0 < d ∨ ∃ S : Set α, MeasurableSet S ∧ 0 < μ S ∧
        ∀ x ∈ S, Gfun (h x) ≠ s * h x + d ∧ F x ≠ 0) :
    let s := (Gfun yb - Gfun ya) / (yb - ya)
    let d := Gfun ya - s * ya
    0 ≤ s ∧ 0 ≤ d ∧
      (∀ x, (Gfun (h x) - (s * h x + d)) * F x ≤ 0) ∧
      (∫ x, G x * F x ∂μ) < 0 := by
  intro s d
  have _ := hGnonneg
  have hsub : 0 < yb - ya := sub_pos.mpr hyab
  have hyb0 : 0 ≤ yb := hya.trans hyab.le
  have hs0 : 0 ≤ s := div_nonneg (sub_nonneg.mpr (hGmono (mem_Ici.mpr hya) (mem_Ici.mpr hyb0) hyab.le)) hsub.le
  have hd0 : 0 ≤ d := by
    have h0_le := chord_left_ge hGconc le_rfl hya hyab
    dsimp at h0_le
    rw [hG0, mul_zero, zero_add] at h0_le
    exact h0_le
  have hpt : ∀ x, (Gfun (h x) - (s * h x + d)) * F x ≤ 0 := by
    intro x
    by_cases h1 : h x ≤ ya
    · have hle := chord_left_ge hGconc (h0 x) h1 hyab
      exact mul_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr hle) (hF_left x h1)
    · by_cases h2 : yb ≤ h x
      · have hle := chord_right_ge hGconc hya hyab h2
        exact mul_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr hle) (hF_right x h2)
      · have hya_le : ya ≤ h x := le_of_not_ge h1
        have hyb_le : h x ≤ yb := le_of_not_ge h2
        have hge := chord_interior_le hGconc hya hyab hya_le hyb_le
        exact mul_nonpos_of_nonneg_of_nonpos (sub_nonneg.mpr hge) (hF_in x hya_le hyb_le)
  refine ⟨hs0, hd0, hpt, ?_⟩
  have hlin_int : Integrable (fun x => (s * h x + d) * F x) μ := by
    have h1 : Integrable (fun x => s * (h x * F x)) μ := hhFint.const_mul s
    have h2 : Integrable (fun x => d * F x) μ := hFint.const_mul d
    have hfun : (fun x => (s * h x + d) * F x) = (fun x => s * (h x * F x) + d * F x) := by
      ext x; ring
    rw [hfun]
    exact h1.add h2
  have hdiff_int : Integrable (fun x => (s * h x + d) * F x - G x * F x) μ := hlin_int.sub hGFint
  have hdiff_nonneg : ∀ x, 0 ≤ (s * h x + d) * F x - G x * F x := by
    intro x
    rw [hGdef]
    linarith [hpt x]
  have hlin_val : (∫ x, (s * h x + d) * F x ∂μ) = s * (∫ x, h x * F x ∂μ) + d * (∫ x, F x ∂μ) := by
    have h1 : (fun x => (s * h x + d) * F x) = (fun x => s * (h x * F x) + d * F x) := by
      ext x; ring
    rw [h1, integral_add (hhFint.const_mul s) (hFint.const_mul d), integral_const_mul, integral_const_mul]
  rcases hstrict with hd_pos | ⟨S, hSm, hSpos, hSstrict⟩
  · have hGF_le : (∫ x, G x * F x ∂μ) ≤ (∫ x, (s * h x + d) * F x ∂μ) := by
      refine integral_mono hGFint hlin_int (fun x => ?_)
      linarith [hdiff_nonneg x]
    have hlin_neg : (∫ x, (s * h x + d) * F x ∂μ) < 0 := by
      rw [hlin_val]
      have ht1 : s * (∫ x, h x * F x ∂μ) ≤ 0 := mul_nonpos_of_nonneg_of_nonpos hs0 hhFnonpos
      have ht2 : d * (∫ x, F x ∂μ) < 0 := mul_neg_of_pos_of_neg hd_pos hFneg
      linarith
    exact hGF_le.trans_lt hlin_neg
  · have hset_pos : 0 < ∫ x in S, ((s * h x + d) * F x - G x * F x) ∂μ := by
      rw [setIntegral_pos_iff_support_of_nonneg_ae (ae_of_all _ hdiff_nonneg) hdiff_int.integrableOn]
      have hsub_supp : S ⊆ Function.support (fun x => (s * h x + d) * F x - G x * F x) ∩ S := by
        intro x hx
        refine ⟨?_, hx⟩
        obtain ⟨hne1, hne2⟩ := hSstrict x hx
        have hlt : (Gfun (h x) - (s * h x + d)) * F x < 0 :=
          lt_of_le_of_ne (hpt x) (mul_ne_zero (sub_ne_zero.mpr hne1) hne2)
        rw [Function.mem_support, hGdef]
        linarith
      exact hSpos.trans_le (measure_mono hsub_supp)
    have hfull_pos : 0 < ∫ x, ((s * h x + d) * F x - G x * F x) ∂μ := by
      have hle : (∫ x in S, ((s * h x + d) * F x - G x * F x) ∂μ) ≤
          ∫ x, ((s * h x + d) * F x - G x * F x) ∂μ :=
        setIntegral_le_integral hdiff_int (ae_of_all _ hdiff_nonneg)
      exact hset_pos.trans_le hle
    rw [integral_sub hlin_int hGFint] at hfull_pos
    have hlin_nonpos : (∫ x, (s * h x + d) * F x ∂μ) ≤ 0 := by
      rw [hlin_val]
      have ht1 : s * (∫ x, h x * F x ∂μ) ≤ 0 := mul_nonpos_of_nonneg_of_nonpos hs0 hhFnonpos
      have ht2 : d * (∫ x, F x ∂μ) ≤ 0 := mul_nonpos_of_nonneg_of_nonpos hd0 hFneg.le
      linarith
    linarith

/-- Left-only positive flank exclusion on `[0, ∞)`. -/
theorem left_only_strict
    (a : ℝ) (ha : 0 ≤ a)
    (Q F : ℝ → ℝ)
    (hQmono : MonotoneOn Q (Ici (0 : ℝ)))
    (hQpos : ∀ x ∈ Ioi (0 : ℝ), 0 < Q x)
    (hFint : IntegrableOn F (Ici (0 : ℝ)))
    (hQFint : IntegrableOn (fun x => Q x * F x) (Ici (0 : ℝ)))
    (hFneg : (∫ x in Ici (0 : ℝ), F x) < 0)
    (hFleft : ∀ x ∈ Icc (0 : ℝ) a, 0 ≤ F x)
    (hFright : ∀ x ∈ Ioi a, F x ≤ 0) :
    (∫ x in Ici (0 : ℝ), Q x * F x) < 0 := by
  rcases eq_or_lt_of_le ha with rfl | ha_pos
  · have hFneg_ioi : (∫ x in Ioi (0 : ℝ), F x) < 0 := by
      rwa [← integral_Ici_eq_integral_Ioi]
    have hQF_ioi : IntegrableOn (fun x => Q x * F x) (Ioi (0 : ℝ)) :=
      hQFint.mono_set Ioi_subset_Ici_self
    have hneg_ioi : IntegrableOn (fun x => -(Q x * F x)) (Ioi (0 : ℝ)) := hQF_ioi.neg
    have hnonneg_ae : ∀ᵐ x ∂(volume.restrict (Ioi (0 : ℝ))), 0 ≤ -(Q x * F x) := by
      filter_upwards [ae_restrict_mem measurableSet_Ioi] with x hx
      have hle := mul_nonpos_of_nonneg_of_nonpos (hQpos x hx).le (hFright x hx)
      linarith
    have hint_nonneg : 0 ≤ ∫ x in Ioi (0 : ℝ), -(Q x * F x) :=
      integral_nonneg_of_ae hnonneg_ae
    have hint_ne : (∫ x in Ioi (0 : ℝ), -(Q x * F x)) ≠ 0 := by
      intro hzero
      have hae_zero : (fun x => -(Q x * F x)) =ᵐ[volume.restrict (Ioi (0 : ℝ))] 0 :=
        (integral_eq_zero_iff_of_nonneg_ae hnonneg_ae hneg_ioi).1 hzero
      have hF_ae : F =ᵐ[volume.restrict (Ioi (0 : ℝ))] 0 := by
        filter_upwards [ae_restrict_mem measurableSet_Ioi, hae_zero] with x hx hzx
        have hq : Q x ≠ 0 := (hQpos x hx).ne'
        have hmul : Q x * F x = 0 := by linarith [show -(Q x * F x) = 0 from hzx]
        exact (mul_eq_zero.mp hmul).resolve_left hq
      have hF_int_zero : (∫ x in Ioi (0 : ℝ), F x) = 0 := integral_eq_zero_of_ae hF_ae
      linarith
    have hint_pos : 0 < ∫ x in Ioi (0 : ℝ), -(Q x * F x) := lt_of_le_of_ne hint_nonneg hint_ne.symm
    rw [integral_neg] at hint_pos
    rw [integral_Ici_eq_integral_Ioi]
    linarith
  · have hQa_pos : 0 < Q a := hQpos a ha_pos
    have hpt : ∀ x ∈ Ici (0 : ℝ), Q x * F x ≤ Q a * F x := by
      intro x hx
      rcases le_or_gt x a with hxa | hax
      · have hle : Q x ≤ Q a := hQmono hx (mem_Ici.mpr ha) hxa
        exact mul_le_mul_of_nonneg_right hle (hFleft x ⟨hx, hxa⟩)
      · have hle : Q a ≤ Q x := hQmono (mem_Ici.mpr ha) hx hax.le
        exact mul_le_mul_of_nonpos_right hle (hFright x hax)
    have hQaFint : IntegrableOn (fun x => Q a * F x) (Ici (0 : ℝ)) := hFint.const_mul (Q a)
    have hle_int : (∫ x in Ici (0 : ℝ), Q x * F x) ≤ ∫ x in Ici (0 : ℝ), Q a * F x :=
      setIntegral_mono_on hQFint hQaFint measurableSet_Ici hpt
    rw [integral_const_mul] at hle_int
    have hneg_rhs : Q a * (∫ x in Ici (0 : ℝ), F x) < 0 := mul_neg_of_pos_of_neg hQa_pos hFneg
    exact hle_int.trans_lt hneg_rhs

/-- Half-line strip maximum exclusion. -/
theorem strip_max_exclusion
    (δ R₀ : ℝ) (hδ : 0 < δ)
    (R : ℝ → ℝ → ℝ)
    (hRcont : ContinuousOn (fun p : ℝ × ℝ => R p.1 p.2) (Icc (0 : ℝ) 1 ×ˢ Ici δ))
    (hRedge : ∀ c, δ ≤ c → R 0 c = R₀)
    (hRescape : ∀ ε > 0, ∃ M ≥ δ, ∀ t ∈ Icc (0 : ℝ) 1, ∀ c ≥ M, R t c ≤ R₀ + ε)
    (hstrict : ∃ t₀ ∈ Icc (0 : ℝ) 1, ∃ c₀ ≥ δ, R₀ < R t₀ c₀)
    (X Y : ℝ → ℝ → ℝ)
    (hderiv_c : ∀ t ∈ Ioo (0 : ℝ) 1 ∪ {1}, ∀ c ≥ δ,
      HasDerivWithinAt (fun u => R t u) (X t c) (Ici c) c)
    (hderiv_t : ∀ t ∈ Ioo (0 : ℝ) 1 ∪ {1}, ∀ c ≥ δ,
      HasDerivWithinAt (fun u => R u c) (Y t c) (Iic t) t) :
    ∃ t ∈ Icc (0 : ℝ) 1, ∃ c ≥ δ, 0 < t ∧ X t c ≤ 0 ∧ 0 ≤ Y t c := by
  rcases hstrict with ⟨t₀, ht₀, c₀, hc₀, hRgt⟩
  have _ := hδ
  let ε : ℝ := (R t₀ c₀ - R₀) / 2
  have hε : 0 < ε := by dsimp [ε]; linarith
  rcases hRescape ε hε with ⟨M, hMδ, hM⟩
  have hc₀_lt_M : c₀ < M := by
    by_contra hle
    have hle' : M ≤ c₀ := not_lt.mp hle
    have hbd := hM t₀ ht₀ c₀ hle'
    dsimp [ε] at hbd
    linarith
  set K : Set (ℝ × ℝ) := Icc (0 : ℝ) 1 ×ˢ Icc δ M
  have hKcomp : IsCompact K := isCompact_Icc.prod isCompact_Icc
  have hKsub : K ⊆ Icc (0 : ℝ) 1 ×ˢ Ici δ := prod_mono_right Icc_subset_Ici_self
  have hKnonempty : K.Nonempty := ⟨(t₀, c₀), ⟨ht₀, hc₀, hc₀_lt_M.le⟩⟩
  have hRcontK : ContinuousOn (fun p : ℝ × ℝ => R p.1 p.2) K := hRcont.mono hKsub
  obtain ⟨⟨t, c⟩, htK, hmax⟩ := hKcomp.exists_isMaxOn hKnonempty hRcontK
  have hmem_t : t ∈ Icc (0 : ℝ) 1 := htK.1
  have hmem_c : c ∈ Icc δ M := htK.2
  have hcδ : δ ≤ c := hmem_c.1
  have hR_ge : R t₀ c₀ ≤ R t c := hmax (show ((t₀, c₀) : ℝ × ℝ) ∈ K from ⟨ht₀, hc₀, hc₀_lt_M.le⟩)
  have ht_pos : 0 < t := by
    rcases eq_or_lt_of_le hmem_t.1 with ht0 | hpos
    · have hEq : R t c = R₀ := by
        rw [← ht0]
        exact hRedge c hcδ
      linarith
    · exact hpos
  have hc_lt_M : c < M := by
    by_contra hle
    have hc_eq : M ≤ c := not_lt.mp hle
    have hbd := hM t hmem_t c hc_eq
    dsimp [ε] at hbd
    linarith
  have ht_in : t ∈ Ioo (0 : ℝ) 1 ∪ {1} := by
    rcases eq_or_lt_of_le hmem_t.2 with ht1 | hlt1
    · exact Or.inr ht1
    · exact Or.inl ⟨ht_pos, hlt1⟩
  have hXc : X t c ≤ 0 := by
    have hd := hderiv_c t ht_in c hcδ
    rw [hasDerivWithinAt_iff_tendsto_slope] at hd
    have hsub_f : 𝓝[Ioo c M] c ≤ 𝓝[Ici c \ {c}] c := by
      refine nhdsWithin_mono c ?_
      intro u hu
      exact ⟨hu.1.le, hu.1.ne'⟩
    have hlim := hd.mono_left hsub_f
    have hnonpos : ∀ᶠ u in 𝓝[Ioo c M] c, slope (fun u => R t u) c u ≤ 0 := by
      filter_upwards [self_mem_nhdsWithin] with u hu
      rw [slope_def_field]
      have huK : (t, u) ∈ K := ⟨hmem_t, hcδ.trans hu.1.le, hu.2.le⟩
      have hRu : R t u ≤ R t c := hmax huK
      exact div_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr hRu) (sub_pos.mpr hu.1).le
    have : (𝓝[Ioo c M] c).NeBot := mem_closure_iff_nhdsWithin_neBot.mp (by
      rw [closure_Ioo hc_lt_M.ne]
      exact left_mem_Icc.mpr hc_lt_M.le)
    exact le_of_tendsto hlim hnonpos
  have hYt : 0 ≤ Y t c := by
    have hd := hderiv_t t ht_in c hcδ
    rw [hasDerivWithinAt_iff_tendsto_slope] at hd
    have hsub_f : 𝓝[Ioo 0 t] t ≤ 𝓝[Iic t \ {t}] t := by
      refine nhdsWithin_mono t ?_
      intro u hu
      exact ⟨hu.2.le, hu.2.ne⟩
    have hlim := hd.mono_left hsub_f
    have hnonneg : ∀ᶠ u in 𝓝[Ioo 0 t] t, 0 ≤ slope (fun u => R u c) t u := by
      filter_upwards [self_mem_nhdsWithin] with u hu
      rw [slope_def_field]
      have huK : (u, c) ∈ K := ⟨⟨hu.1.le, hu.2.le.trans hmem_t.2⟩, hmem_c⟩
      have hRu : R u c ≤ R t c := hmax huK
      exact div_nonneg_of_nonpos (sub_nonpos.mpr hRu) (sub_neg.mpr hu.2).le
    have : (𝓝[Ioo 0 t] t).NeBot := mem_closure_iff_nhdsWithin_neBot.mp (by
      rw [closure_Ioo ht_pos.ne]
      exact right_mem_Icc.mpr ht_pos.le)
    exact ge_of_tendsto hlim hnonneg
  exact ⟨t, hmem_t, c, hcδ, ht_pos, hXc, hYt⟩

end HalfLineConcave
