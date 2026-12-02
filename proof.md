# A geometric sufficient condition for the Levin–Wen entropy

For a partition of the sites into $A,B,C,O$, put $J_\rho(A,B,C)=I_\rho(A:C\mid B)$. Thus $J=S(AB)+S(BC)-S(B)-S(ABC)$, with natural logarithms. A Levin–Wen partition has $B$ in two pieces separating $A$ from $C$ on an annulus. Its estimator is $J/2$. The target value is $\log\mathcal D$, where $\mathcal D$ is the total quantum dimension determined independently from the phase. The question asks for sufficient conditions on a fixed partition or on the state. We give one that permits gates crossing the cut, and a second result for square-free local dimensions in [the stabilizer proof](squarefree.md). [Official problem](https://openrsi.foundation/openrsi-physics/#commons/p/PC-257)

## 1. A two-sided test on the support of a circuit

Let $\rho$ be a reference lattice state, $U$ a specified circuit and $\tau=U\rho U^\dagger$. Choose nested regions $A_-\subseteq A\subseteq A_+$ and $C_-\subseteq C\subseteq C_+$. Require $A_+,B,C_+$ pairwise disjoint. Write $\mathcal M(X)$ for the full algebra of operators supported on $X$, extended by identities elsewhere. Check the following inclusions before computing any entropy of $\tau$.

| Region | Backwards from the measured region | Forwards from the smaller reference region |
|---|---|---|
| $A$ | $U^\dagger\mathcal M(A)U\subseteq\mathcal M(A_+)$ | $U\mathcal M(A_-)U^\dagger\subseteq\mathcal M(A)$ |
| $C$ | $U^\dagger\mathcal M(C)U\subseteq\mathcal M(C_+)$ | $U\mathcal M(C_-)U^\dagger\subseteq\mathcal M(C)$ |

For the conditioning region require $U^\dagger\mathcal M(B)U=\mathcal M(B)$. For example, this holds if each gate acts wholly inside or wholly outside $B$. For $A$ and $C$, one may follow the gates intersecting each support, in the order of conjugation. Including every site in every such gate gives a sufficient support bound.

**Theorem.** Under these conditions,
$$
 J_\rho(A_-,B,C_-)\ \leq\ J_\tau(A,B,C)\ \leq\ J_\rho(A_+,B,C_+).
$$
In particular, if both reference values equal $2\log\mathcal D$, then the specified partition gives exactly $\log\mathcal D$ in $\tau$. If along growing annuli both reference values converge to $2\log\mathcal D$, the same conclusion holds in the limit. A circuit of uniformly bounded depth and range preserves the phase. Conjugating a gapped finite-range parent Hamiltonian by it also preserves the gap and a uniformly finite interaction range.

*Proof.* The map $X\mapsto U^\dagger XU$ from the measured $A$ algebra to the $A_+$ algebra is a unital *-homomorphism. Its trace dual is a quantum channel from $A_+$ to $A$. The corresponding map for $C$ gives a channel from $C_+$ to $C$. On $B$ it gives a unitary change of basis, since any automorphism of a full finite matrix algebra is inner. On any product of observables on $A,B,C$, conjugation gives the product of these three images. Such products span the measured algebra. Thus $\tau_{ABC}$ is the image of $\rho_{A_+BC_+}$ under the tensor product of the three channels, even for an initially correlated state. Conditional mutual information can only decrease under a channel on either outer system. To see this, dilate the channel to a local isometry and use the chain rule $I(AA':C\mid B)=I(A:C\mid B)+I(A':C\mid AB)$ and strong subadditivity when discarding $A'$. Unitaries on $B$ preserve $J$. This proves the upper bound. Using $U^\dagger$ and the forward inclusions gives channels from the measured state back to $\rho_{A_-BC_-}$, proving the lower bound. ∎

These restrictions allow a non-Clifford gate to entangle sites on opposite sides of the measured ring. They allow arbitrary gates inside $B$ as well. If a candidate circuit mixes $B$ with its exterior and the algebra equality fails, this version of the test is inconclusive. The literature establishes a lower bound for much broader circuit classes and exhibits spurious excess for some of them. The support test uses two bounds to certify equality for a narrower class. [Kim, Levin, Lin, Ranard & Shi, especially Appendix B](https://arxiv.org/pdf/2302.00689)

## 2. A reference geometry check valid for every finite group

Take Kitaev's untwisted quantum double of a finite group $G$ on an oriented, connected cellulation of the sphere. Assume uniformly bounded local geometry in a growing family. Sites are edges. A contractible planar patch in the sphere gives a planar-vacuum example. The electric and magnetic commuting projectors impose vertex gauge invariance and face flatness. A sphere has trivial fundamental group, so every flat configuration is $g_{uv}=h_u^{-1}h_v$. The simultaneous left multiplication of all vertex labels $h_v$ identifies exactly the assignments for the same configuration. Vertex gauge transformations act transitively on them, so the normalized vacuum is the equal superposition of $|G|^{|V|-1}$ basis vectors. Sectors are indexed by a conjugacy class $K$ and an irreducible representation $\pi$ of the centralizer of $k\in K$. Their dimensions are $|K|\dim\pi$. Since the sum of squared irreducible dimensions of a finite group is its order, $\sum_{K,\pi}(|K|\dim\pi)^2=\sum_K |K|^2|G|/|K|=|G|^2$. Thus $\mathcal D=|G|$. [Kitaev](https://arxiv.org/abs/quant-ph/9707021) · [Cui et al., §3.4](https://arxiv.org/pdf/1908.02829)

For an edge cut $X,Y$, let $b(X)$ count vertices incident to an edge of each side. Let $r,s$ count the connected components of the two edge subgraphs, ignoring isolated vertices without an edge on that side. For the nonempty cuts below all components meet the interface. If at least one of the two sides is connected, the nonzero Schmidt weights are equal and
$$
 S(X)=(b(X)-r-s+1)\log |G|.
$$
To prove this, fix the group labels on the $b(X)$ interface vertices and sum independently over internal vertex labels on each side. On side $X$ this gives a vector of boundary-conditioned edge configurations. Two such vectors coincide after normalization exactly when the boundary labels differ by a common left multiplication on each connected component of $X$. To check this, identical edge values imply $h'_v h_v^{-1}$ is constant along each edge, and the converse follows by relabeling the internal variables. Otherwise the supports in the edge basis are disjoint. Each component has a boundary label, so with fixed boundary labels the map from the internal assignments to configurations is injective. The vector norms are consequently constant. The same argument applies to $Y$.

If $r=1$, the $X$ orbits (one common multiplier) refine the $Y$ orbits (one multiplier per component). Each $Y$ orbit contains $|G|^{s-1}$ distinct $X$ orbits. Grouping by $Y$ orbits gives orthogonal equal-norm vectors on $X$ paired with orthonormal vectors on $Y$. Hence there are $|G|^{b(X)-s}$ equal Schmidt weights. Exchanging $X,Y$ proves the other case. This count uses left orbits and applies to noncommuting group elements.

**Geometry criterion.** Check the following pairs of component counts for each of the two reference partitions in section 1.

| $X$ | $AB$ | $BC$ | $B$ | $ABC$ |
|---|---|---|---|---|
| (components of $X$, components of its complement) | (1,1) | (1,1) | (2,1) | (1,2) |

Require also that no vertex is incident to edges of both $A$ and $C$ in the partition being checked. The coefficient of $\log|G|$ from interface vertices in $J$ then vanishes vertex by vertex. At a vertex without incident $A$ edges, $AB$ has the same local membership as $B$, and $ABC$ the same as $BC$. The case without $C$ is the reverse. The four component corrections add to $-1-1+2+2=2$. Both reference values are therefore $2\log|G|$. This gives a sufficient condition involving only the graph, two cuts, the known reference model and the supports of gates. It yields gapped non-stabilizer examples after bounded-depth local changes and applies to non-Abelian doubles as reference models as well. Exact entropy results for the quantum-double fixed points precede this work. [Kato & Naaijkens](https://arxiv.org/abs/1810.02376) · [Cui et al.](https://arxiv.org/pdf/1908.02829)

For example one may take well-separated $A,C$ arcs on a wide annulus and insert gates across the inner boundary in the middle of $A$. Choose an inner and an outer version of $A$ that exclude and contain the entire gate support, respectively, and keep $C,B$ fixed. Provided both cuts satisfy the graph test, the gate can have any matrix elements. This construction persists on arbitrarily large bounded-degree lattices. The small example below verifies the effect of such a gate on the actual reduced states.

## 3. An explicit cut-crossing gate

Embed the cycle $01,12,23,30$ on a sphere. Draw $13$ outside; inside, join 0 to a new vertex 4 by two parallel edges $x,y$, and join 4 to 2. Use $G=\mathbb Z_2$. Take $B=\{12,30\}$, $C=\{23\}$, $A_-=\{01\}$, $A=\{01,x\}$, and $A_+=\{01,x,y\}$. The reference partitions satisfy the graph criterion. A controlled rotation on $x,y$ acts as identity when $x=0$. When $x=1$, it sends $|1\rangle_y$ to $(3|0\rangle_y+4|1\rangle_y)/5$ and $|0\rangle_y$ to $(4|0\rangle_y-3|1\rangle_y)/5$. It crosses from measured $A$ to its complement and obeys both support conditions. The vacuum has $x=y$. After rotation some computational-basis amplitudes have different nonzero magnitudes. A pure qubit Pauli stabilizer state has equal magnitudes on its support (the diagonal stabilizers impose affine constraints and the shift stabilizers act transitively there), so the dressed state lies outside that class.

The nonzero spectra of $AB$ and $ABC$ after the gate consist of the probabilities $(4/5,1/5)$ multiplied by an independent uniform distribution on eight and four elements, respectively. Before the gate these two spectra were uniform on sixteen and eight elements. The two entropies consequently change by the same nonzero amount $h(1/5)-\log 2$, where $h$ is binary entropy in nats. The $BC$ and $B$ spectra stay uniform on eight and four elements. This gives $J=2\log 2$ before and after the gate. The finite computations are independent checks of the general argument. [Dressing calculation](verify_dressing.py) · [Finite-group calculation](verify_group.py) · [Recorded output](check_output.txt)

## Scope

The two-sided test applies to any reference with calculable inner and outer values. The finite-group graph hypotheses make those values explicit for one family. Additional [algebraic conditions](certificates.md) apply directly to a reduced state even when a circuit description is unavailable. The results address the Levin–Wen option in PC-257. A geometric prescription valid for every interacting gapped state, and an extension of the prime concave-partition theorem to all prime powers, are open here.
