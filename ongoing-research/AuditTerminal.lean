import Mathlib.Tactic.Linarith
import Mathlib.Basic.Real.Basic

namespace TuzaTerminal

-- p is the mass of triple witnesses. The sites are independent.
theorem surcharge (p cap a b : ℝ)
    (hp : 0 ≤ p) (hc : p ≤ cap) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    0 ≤ a * (p*cap - p^2) + b * (cap-p) := by
  have h : 0 ≤ p*cap - p^2 := by
    nlinarith [mul_nonneg hp (sub_nonneg.mpr hc)]
  exact add_nonneg (mul_nonneg ha h) (mul_nonneg hb (sub_nonneg.mpr hc))

-- Integer expression used in both local price tests.
theorem diagonal (a b N u v : ℝ)
    (hu : u = 0 ∨ u = 1) (hv : v = 0 ∨ v = 1) :
    a*(u+v-2*N*u*v)+b*(2-N*(u+v)) =
      (1-u)*(1-v)*(2*b) + (u*(1-v)+v*(1-u))*(a+(2-N)*b)
        + u*v*((2-2*N)*(a+b)) := by
  rcases hu with h|h <;> rcases hv with g|g <;> subst u <;> subst v <;> linarith

theorem terminal (t Y g R maxR : ℝ) (hg : g ≤ R)
    (hB : R + t ≤ maxR) (hs : 0 < g-maxR+Y) : t < Y := by
  linarith

end TuzaTerminal
#print axioms TuzaTerminal.surcharge
#print axioms TuzaTerminal.diagonal
#print axioms TuzaTerminal.terminal
