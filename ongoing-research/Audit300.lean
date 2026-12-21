import Mathlib.Tactic.Linarith
import Mathlib.Data.Real.Basic

namespace TuzaCut

theorem strip (x d z : ℝ)
    (hz : 0 ≤ z) (hz1 : z ≤ 1)
    (hd : d ≤ 1/4 + x + z/4) (hx : 0 ≤ x)
    (hb : 4*x < (1-z)*d) : x < 1/12 := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hz1) (sub_nonneg.mpr hd), mul_nonneg hz hx]

theorem pruning (j : ℝ) (hj : 36/1000 ≤ j) (hj' : j ≤ 4/100) :
    5/1000 < 16/100*j - j^2/4 := by
  nlinarith

theorem pruning2 (a : ℝ) (ha : 6/100 ≤ a) (ha' : a ≤ 64/1000) :
    5/1000 < a/10 - a^2/4 := by
  nlinarith

theorem restore (a z : ℝ) (ha : a ≤ 6/100) (hz : z^2 ≤ 5/1000) :
    1/2 - a/2 + z < 2*(34/100-a) := by
  have : z < 8/100 := by nlinarith
  linarith

theorem concave (n k : ℝ) (hn : 300 ≤ n) (hk : 2 ≤ k)
    (hk' : k ≤ 36/1000*n) :
    13/4*k^2 - 2*k ≤ (16/100*k - 1/4)*n := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hk) (sub_nonneg.mpr hk'),
    mul_nonneg (sub_nonneg.mpr hn) (sub_nonneg.mpr hk)]

theorem charge (n k r u : ℝ) (hn : 300 ≤ n) (hk : 2 ≤ k)
    (hk' : k ≤ 36/1000*n)
    (hd : u^2 + 16/100*k*n - k^2/4 ≤ n/4 + 2*r) :
    r + k*u + k*(k-1) ≤ 2*r := by
  nlinarith [concave n k hn hk hk', sq_nonneg (k-u)]

theorem oneBad (n r u : ℝ) (hn : 300 ≤ n)
    (hd : n/2-5/4 ≤ n/4 + 2*r) (hu : u^2 ≤ 5/1000*n^2) : u ≤ r := by
  have : u ≤ n/10 := by
    by_contra! h
    nlinarith [mul_pos (sub_pos.mpr h) (show 0 < u+n/10 by linarith)]
  linarith

theorem midpoint (a b c u v : ℝ) :
    2*(a*((u+v)/2)^2+b*((u+v)/2)+c) -
    ((a*u^2+b*u+c)+(a*v^2+b*v+c))/2 = a*u*v+b*(u+v)/2+c := by
  nlinarith

end TuzaCut
#print axioms TuzaCut.strip
#print axioms TuzaCut.pruning
#print axioms TuzaCut.pruning2
#print axioms TuzaCut.restore
#print axioms TuzaCut.charge
#print axioms TuzaCut.oneBad
#print axioms TuzaCut.midpoint
