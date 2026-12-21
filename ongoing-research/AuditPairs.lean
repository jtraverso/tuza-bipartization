import Mathlib.Tactic.Linarith
import Mathlib.Basic.Real.Basic

namespace TuzaPairs

theorem unionBound (u a g s D neighbors overlaps : ℝ)
    (hl : D - g - s ≤ neighbors)
    (hu : neighbors - overlaps ≤ a)
    (ho : overlaps ≤ 3*u*(u-1)/2) :
    D - g - s ≤ a + 3*u*(u-1)/2 := by linarith

theorem budget (B M E L lost eCore eFree eMin A : ℝ)
    (hB : B = A - eMin + L) (hM : eCore + M ≤ A)
    (h : eFree = eCore + L - lost + E) (hmin : eMin ≤ eFree) :
    lost ≤ B-M+E := by linarith

theorem excess (p K E single double : ℝ)
    (hp : double + E ≤ p) (hk : single + double ≤ K)
    (hs : 0 ≤ single) :
    single + 2*double ≤ 2*K ∧ single + 2*double ≤ K+p-E := by
  constructor <;> linarith

theorem vertex (s t D g M : ℝ) (hs : 0 ≤ s) (ht : s ≤ t) (hD : 0 ≤ D)
    (hg : 0 ≤ g) (hc : D-s-t ≤ g) (hm : s*t ≤ M) :
    D*(2*s-g) ≤ 4*M := by
  by_cases h : 2*t ≤ D
  · nlinarith [mul_nonneg (show 0 ≤ D-2*s by linarith) (sub_nonneg.mpr h),
      mul_nonneg hD (show 0 ≤ g-D+2*t by linarith)]
  · nlinarith [mul_nonneg hD hg, mul_nonneg hs (show 0 ≤ 2*t-D by linarith)]

end TuzaPairs

#print axioms TuzaPairs.unionBound
#print axioms TuzaPairs.budget
#print axioms TuzaPairs.excess
#print axioms TuzaPairs.vertex
