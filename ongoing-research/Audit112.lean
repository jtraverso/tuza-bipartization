import Mathlib.Tactic.Linarith
import Mathlib.Basic.Real.Basic

namespace Tuza112

theorem common (D s g M : ℝ) (k : ℝ) (hk : 0 < k) (hd : 4*k ≤ D)
    (hm : 0 ≤ M) (h : D*(2*s-g) ≤ 4*M) :
    k*(2*s-g) ≤ M := by
  by_contra! hb
  have hx : 0 < 2*s-g := by
    by_contra! h'
    nlinarith [mul_nonpos_of_nonneg_of_nonpos hk.le h']
  nlinarith [mul_nonneg (sub_nonneg.mpr hd) hx.le]

theorem budget (n k r S W E M G L : ℝ)
    (hS : 2*S ≤ M+G)
    (hE : E+2*W ≤ 2*k*(k-1))
    (hM : M+G ≤ n/4+2*r-k*n/2+k^2/4+L+E)
    (hL : 4*(L+2*k*(k-1)) ≤ 2*k*n-k^2-n) :
    r+S+W ≤ 2*r := by linarith

theorem one (r M s n : ℝ) (hn : 5 ≤ n) (hr : n/8-5/8 ≤ r)
    (hm : 64*M ≤ (n-5)^2) (hs : s^2 ≤ M) : s ≤ r := by
  by_contra! h
  nlinarith [mul_pos (show 0 < 8*s-(n-5) by linarith)
    (show 0 < 8*s+(n-5) by linarith)]

end Tuza112
#print axioms Tuza112.common
#print axioms Tuza112.budget
#print axioms Tuza112.one
