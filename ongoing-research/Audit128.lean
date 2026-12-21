import Mathlib.Tactic.Linarith
import Mathlib.Basic.Real.Basic

namespace Tuza128

theorem deficit (n r : ℝ) (hn : 128 ≤ n) (hr : r ≤ 38/10000*n^2) :
    n/4 + 2*r ≤ 956/100000*n^2 := by nlinarith

theorem prune (u : ℝ) (h : 65/1000 ≤ u) (h' : u ≤ 73/1000) :
    956/100000 < 165/1000*u-u^2/4 := by nlinarith

theorem dynamic (u : ℝ) (h : 104/1000 ≤ u) (h' : u ≤ 112/1000) :
    956/100000 < 63/640*u-u^2/20 := by nlinarith

theorem restore (u z : ℝ) (hu : u ≤ 104/1000)
    (hz : z^2 ≤ 956/100000-63/640*u+u^2/20) :
    1/2-u/2+z < 2*(335/1000-u) := by
  by_contra! h
  have a : 0 ≤ z - (17/100 - 3*u/2) := by linarith
  have b : 0 ≤ z + (17/100 - 3*u/2) := by linarith
  nlinarith [mul_nonneg a b, sq_nonneg (u - (51/100-63/640)*5/22)]

theorem vertex (s t D g M : ℝ) (hs : 0 ≤ s) (ht : s ≤ t) (hD : 0 ≤ D)
    (hg : 0 ≤ g) (hc : D-s-t ≤ g) (hm : s*t ≤ M) :
    D*(2*s-g) ≤ 4*M := by
  by_cases h : 2*t ≤ D
  · nlinarith [mul_nonneg (show 0 ≤ D-2*s by linarith) (sub_nonneg.mpr h),
      mul_nonneg hD (show 0 ≤ g-D+2*t by linarith)]
  · nlinarith [mul_nonneg hD hg, mul_nonneg hs (show 0 ≤ 2*t-D by linarith)]

theorem total (S G k D M : ℝ) (hD : 0 < D) (hk : 4*k ≤ D)
    (hm : 0 ≤ M) (h : D*(2*S-G) ≤ 4*k*M) :
    2*S ≤ G+M := by
  by_contra! hb
  nlinarith [mul_pos hD (show 0 < 2*S-G-M by linarith),
    mul_nonneg hm (sub_nonneg.mpr hk)]

theorem charge (n k r S M G : ℝ) (hn : 128 ≤ n) (hk : 2 ≤ k)
    (hk' : k ≤ 65/1000*n) (hs : 2*S ≤ M+G)
    (hd : M+G+165/1000*k*n-k^2/4 ≤ n/4+2*r) :
    r+S+k*(k-1) ≤ 2*r := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hk) (sub_nonneg.mpr hk'),
    mul_nonneg (sub_nonneg.mpr hn) (sub_nonneg.mpr hk)]

theorem oneBad (n r u : ℝ) (hn : 128 ≤ n)
    (hd : n/2-5/4 ≤ n/4+2*r) (hu : u^2 ≤ 956/100000*n^2) : u ≤ r := by
  have : u ≤ n/10 := by
    by_contra! h
    nlinarith [mul_pos (sub_pos.mpr h) (show 0 < u+n/10 by linarith)]
  linarith

theorem union160 (a b s x t C : ℝ) (hb : 0 ≤ b)
    (h : a+b+s ≤ x-t) (hC : 3*a+2*b ≤ C-2*t) :
    3*a+2*b+s ≤ x+2*C/3-7*t/3 := by linarith

end Tuza128
#print axioms Tuza128.deficit
#print axioms Tuza128.prune
#print axioms Tuza128.dynamic
#print axioms Tuza128.restore
#print axioms Tuza128.vertex
#print axioms Tuza128.total
#print axioms Tuza128.charge
#print axioms Tuza128.oneBad
#print axioms Tuza128.union160
