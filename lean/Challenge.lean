import Mathlib.MeasureTheory.Integral.Bochner.Basic
import Mathlib.MeasureTheory.Integral.Bochner.Set
import Mathlib.MeasureTheory.Measure.Lebesgue.Basic
import Mathlib.Analysis.Convex.Function
import Mathlib.Analysis.Calculus.Deriv.Basic

namespace HalfLineConcave

open MeasureTheory Set

/-- Concave chord moment inequality on a measure space: for nondecreasing concave
`G : [0, ∞) → [0, ∞)` with `G 0 = 0`, nonnegative `h`, integrable `F`, `h * F`,
and `G(h) * F` satisfying `∫ F < 0` and `∫ h * F ≤ 0`, any two-crossing or
right-only flank pattern (`F ≤ 0` on `h ∈ [ya, yb]` and `F ≥ 0` outside, with
`0 ≤ ya < yb`) gives pointwise sign `(G(h x) - (s * h x + d)) * F x ≤ 0`,
nonnegative slope `s ≥ 0` and intercept `d ≥ 0`, and strict moment negativity
`∫ G(h) * F < 0` whenever either `0 < d` or `G(h) ≠ s * h + d` and `F ≠ 0`
hold on a measurable set of positive measure. -/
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
    (let s := (Gfun yb - Gfun ya) / (yb - ya)
    let d := Gfun ya - s * ya
    0 ≤ s ∧ 0 ≤ d ∧
      (∀ x, (Gfun (h x) - (s * h x + d)) * F x ≤ 0) ∧
      (∫ x, G x * F x ∂μ) < 0) := by
  sorry

/-- Left-only positive flank exclusion on `[0, ∞)`: if `Q : ℝ → ℝ` is monotone
nondecreasing on `[0, ∞)` and strictly positive on `(0, ∞)`, `a ≥ 0`, `F ≥ 0` on
`[0, a]`, `F ≤ 0` on `(a, ∞)`, and `∫_{[0,∞)} F < 0`, then `∫_{[0,∞)} Q * F < 0`. -/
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
  sorry

/-- Half-line strip maximum exclusion: if `R : [0, 1] × [δ, ∞) → ℝ` (`δ > 0`) is
continuous, constant `R(0, c) = R₀` along the edge `t = 0`, uniformly bounded
above by `R₀ + o(1)` as `c → ∞`, and exceeds `R₀` at some `(t₀, c₀)`, then for
any `X` and `Y` giving the right `c`-derivative and left `t`-derivative of `R`
on `(0, 1] × [δ, ∞)`, there exists `(t, c) ∈ [0, 1] × [δ, ∞)` (constructed in the
proof as a strip maximizer, possibly at `c = δ` or `t = 1`) with `0 < t`,
`X t c ≤ 0`, and `0 ≤ Y t c`. -/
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
  sorry

end HalfLineConcave
