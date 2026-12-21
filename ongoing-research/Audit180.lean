import Mathlib.Tactic.Linarith
import Mathlib.Basic.Real.Basic

namespace Tuza180

theorem strip (x d z : ℝ)
    (hz : 0 ≤ z) (hz1 : z ≤ 1)
    (hd : d ≤ 1/4 + x + z/4) (hx : 0 ≤ x)
    (hb : 4*x < (1-z)*d) : x < 1/12 := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hz1) (sub_nonneg.mpr hd), mul_nonneg hz hx]

theorem pruning (j : ℝ) (hj : 47/1000 ≤ j) (hj' : j ≤ 53/1000) :
    739/100000 < 17/100*j - j^2/4 := by
  nlinarith

theorem pruning2 (a : ℝ) (ha : 98/1000 ≤ a) (ha' : a ≤ 104/1000) :
    739/100000 < a/10 - a^2/4 := by
  nlinarith

theorem restore (a z : ℝ) (ha : a ≤ 98/1000) (hz : z^2 ≤ 739/100000-a/10+a^2/4) :
    1/2 - a/2 + z < 2*(33/100-a) := by
  by_contra! h
  have h₁ : 0 < 16/100 - 3*a/2 := by linarith
  have h₂ : 16/100 - 3*a/2 ≤ z := by linarith
  nlinarith [mul_nonneg (sub_nonneg.mpr h₂)
    (show 0 ≤ z+(16/100-3*a/2) by linarith), sq_nonneg (a-95/1000)]

theorem split (n k : ℕ) (hk : 1000*k < 47*n) :
    k ≤ 8 ∨ (9 ≤ k ∧ 192 ≤ n ∧ (k ≤ 9 ∨ 193 ≤ n)) := by omega

theorem concave (n k : ℝ) (hn : 180 ≤ n) (hk : 2 ≤ k)
    (hk' : k ≤ 47/1000*n) (hint : k ≤ 8 ∨ (9 ≤ k ∧ 192 ≤ n ∧ (k ≤ 9 ∨ 193 ≤ n))) :
    13/4*k^2 - 2*k ≤ (17/100*k - 1/4)*n := by
  rcases hint with h | h
  · nlinarith [mul_nonneg (sub_nonneg.mpr hk) (sub_nonneg.mpr h),
      mul_nonneg (sub_nonneg.mpr hn) (sub_nonneg.mpr hk)]
  · rcases h with ⟨h9, hn9, h9' | hn'⟩
    · nlinarith [mul_nonneg (sub_nonneg.mpr hn9) (sub_nonneg.mpr h9)]
    · nlinarith [mul_nonneg (sub_nonneg.mpr hk) (sub_nonneg.mpr hk'),
        mul_nonneg (sub_nonneg.mpr (show 193 ≤ n by linarith)) (sub_nonneg.mpr hk)]

theorem charge (n k r u : ℝ) (hn : 180 ≤ n) (hk : 2 ≤ k)
    (hk' : k ≤ 47/1000*n)
    (hint : k ≤ 8 ∨ (9 ≤ k ∧ 192 ≤ n ∧ (k ≤ 9 ∨ 193 ≤ n)))
    (hd : u^2 + 17/100*k*n - k^2/4 ≤ n/4 + 2*r) :
    r + k*u + k*(k-1) ≤ 2*r := by
  nlinarith [concave n k hn hk hk' hint, sq_nonneg (k-u)]

theorem oneBad (n r u : ℝ) (hn : 180 ≤ n)
    (hd : n/2-5/4 ≤ n/4 + 2*r) (hu : u^2 ≤ 739/100000*n^2) : u ≤ r := by
  have : u ≤ n/10 := by
    by_contra! h
    nlinarith [mul_pos (sub_pos.mpr h) (show 0 < u+n/10 by linarith)]
  linarith

theorem midpoint (a b c u v : ℝ) :
    2*(a*((u+v)/2)^2+b*((u+v)/2)+c) -
    ((a*u^2+b*u+c)+(a*v^2+b*v+c))/2 = a*u*v+b*(u+v)/2+c := by
  nlinarith

theorem deficit (n r : ℝ) (hn : 180 ≤ n) (hr : r ≤ 3/1000*n^2) :
    n/4 + 2*r ≤ 739/100000*n^2 := by
  nlinarith

theorem initial60 (x y eps d v : ℝ) (he : -(v/4) ≤ eps)
    (hd : d = 1/4+x+eps) (hm : 2*d-4*x+2*y-1/4-v^2/4 < d-2*x) :
    y < x/2 + v/8 + v^2/8 := by
  linarith

theorem penalty (t y m p l0 l1 l2 : ℝ) :
    2*(t-y)*((1-p)*l0+(p-m)*l1+m*l2) =
      2*(t-y)*l0 + 2*(t-y)*p*(l1-l0)+2*(t-y)*m*(l2-l1) := by
  nlinarith

theorem pieces (x y t b L R T P : ℝ)
    (hy : y ≤ t) (ht : t ≤ x)
    (a : -b*T ≤ L) (c : -b*P ≤ R) :
    -2*((x-t)*L+(t-y)*R) ≤ 2*b*((x-t)*T+(t-y)*P) := by
  nlinarith [mul_nonneg (sub_nonneg.mpr ht) (sub_nonneg.mpr a),
    mul_nonneg (sub_nonneg.mpr hy) (sub_nonneg.mpr c)]

end Tuza180
#print axioms Tuza180.split
#print axioms Tuza180.concave
#print axioms Tuza180.pieces
#print axioms Tuza180.deficit
#print axioms Tuza180.initial60
#print axioms Tuza180.penalty
#print axioms Tuza180.strip
#print axioms Tuza180.pruning
#print axioms Tuza180.pruning2
#print axioms Tuza180.restore
#print axioms Tuza180.charge
#print axioms Tuza180.oneBad
#print axioms Tuza180.midpoint
