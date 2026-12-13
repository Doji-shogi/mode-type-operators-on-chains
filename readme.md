# Mode-type operators (Horiuchi 1988) and nondecreasing semilattice operations on chains

This note records a correspondence between a 1988 paper in *Fuzzy Sets and Systems* and
terminology that became standard in aggregation function theory only afterwards. It is
posted because the 1988 paper uses vocabulary that predates the current terms and is
therefore difficult to find by keyword search.

Posted by Kiyomitsu Horiuchi (Konan University, Kobe, Japan), author of the 1988 paper.

## The 1988 paper

K. Horiuchi, "Mode-type operators on fuzzy sets", *Fuzzy Sets and Systems* **27**(2):131–139, 1988.
<https://doi.org/10.1016/0165-0114(88)90143-1>

From the abstract: the paper characterizes the class of operators that are *pointwise*,
*commutative*, *associative*, *compatible* and *averaging*, and shows that this class
coincides with the class of mode-type operators.

The question the paper answers can be put as: besides the median-type operators, are there
any commutative, associative, order-compatible, averaging operations? The answer is the
class of mode-type operators, of which the median-type operators are the single-peaked case.

## Terminology

| 1988 wording | current usage |
| --- | --- |
| compatible | nondecreasing / order-preserving: `a ≤ b ⟹ a∗c ≤ b∗c` |
| averaging | internal: `min(a,b) ≤ a∗b ≤ max(a,b)` |
| pointwise | the operation is lifted to fuzzy sets pointwise on membership degrees |

None of these three terms is used with these meanings in the later literature on uninorms
and aggregation functions, which is the likely reason the paper is not cited there.

## Definition

Let `L` be a totally ordered set and `f : I → L` a function such that, for every closed
interval `[a,b] ⊆ I`, the value `m = sup{ f(x) : x ∈ [a,b] }` is attained on `[a,b]`, and
`C = { c ∈ [a,b] : f(c) = m }` contains its own supremum. The mode-type operator induced
by `f` is

```
a *_f b  =  sup { c ∈ [a∧b, a∨b] : f(c) = m },    m = sup { f(x) : x ∈ [a∧b, a∨b] }.
```

Informally, `a *_f b` is the point of `[a∧b, a∨b]` at which `f` is largest — the rightmost
one when several attain the maximum. Hence *mode*-type, as against the *median* of `a` and `b`.

A general, `L`-valued form of this definition appears as Definition 8 of:
堀内清光『ファジィ数学』大阪教育図書, ISBN 4-271-30013-6 (in Japanese).

On a finite chain the two regularity conditions above hold for every `f`, so every
`f : L_n → L_n` induces such an operator.

## Relation to the current literature

On a chain, the conditions

* commutative, associative, **averaging**, nondecreasing, and
* commutative, associative, **idempotent**, nondecreasing

define the same class. Averaging implies idempotency; conversely, if `a ≤ b` then
`a = F(a,a) ≤ F(a,b) ≤ F(b,b) = b` by monotonicity. The latter is exactly a
**nondecreasing (order-preserving) semilattice operation on a chain**.

That class is characterized in

> J. Devillet and B. Teheux, "Associative, idempotent, symmetric, and order-preserving
> operations on chains", *Order* **37**(1):45–58, 2020. [arXiv:1805.11936](https://arxiv.org/abs/1805.11936)

where, on a finite chain, the associated semilattice orders are shown to be those whose
Hasse diagram is a binary tree, and are counted by the Catalan numbers.

Equivalently, `a *_f b` is the lowest common ancestor of `a` and `b` in the Cartesian tree
of `f`; this makes associativity, idempotency and internality immediate, and gives the
Catalan count, since the operator depends on `f` only through that tree.

### Special cases, by the shape of `f`

| shape of `f` | resulting operator |
| --- | --- |
| strictly unimodal, peak at `α` | `median(a, b, α)`; `α` is an absorbing element |
| single valley at `e` | quasitrivial (conservative) with neutral element `e`: an **idempotent uninorm**. There are `2^(n-1)` of these on an `n`-element chain |
| two or more peaks | neither quasitrivial nor possessing a neutral element; outside the uninorm literature |

So the idempotent uninorms form the subclass with a neutral element, and the median-type
operators the subclass arising from a strictly unimodal `f`.

## References

* E. Czogała, J. Drewniak. Associative monotonic operations in fuzzy set theory.
  *Fuzzy Sets and Systems* **12**(3):249–269, 1984.
* K. Horiuchi. Mode-type operators on fuzzy sets. *Fuzzy Sets and Systems* **27**(2):131–139, 1988.
* B. De Baets. Idempotent uninorms. *European Journal of Operational Research* **118**:631–642, 1999.
* J. Martín, G. Mayor, J. Torrens. On locally internal monotonic operations.
  *Fuzzy Sets and Systems* **137**:27–42, 2003.
* M. Couceiro, J. Devillet, J.-L. Marichal. Characterizations of idempotent discrete uninorms.
  *Fuzzy Sets and Systems* **334**:60–72, 2018.
* J. Devillet, B. Teheux. Associative, idempotent, symmetric, and order-preserving operations
  on chains. *Order* **37**(1):45–58, 2020.
* D. Black. On the rationale of group decision-making.
  *Journal of Political Economy* **56**(1):23–34, 1948.

## Keywords

mode-type operator, median-type operator, averaging operator, internal operation,
compatible operation, nondecreasing semilattice operation, order-preserving semilattice,
idempotent uninorm, quasitrivial, conservative, locally internal, single-peaked,
Cartesian tree, Catalan number, finite chain, fuzzy sets, aggregation function.
