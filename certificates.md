# Two tests using operators on the ring

These tests use the same Levin–Wen partition as [the geometric argument](proof.md). Write $R=ABC$. In each test the total anyon dimension $\mathcal D$ must be known independently, for example from the fusion rules. The conditions certify a given geometry. Calculating the groups or matrices need not be efficient on an arbitrary input.

## Stabilizers in any cyclic local dimension

Let $S$ be a commuting subgroup of the generalized Pauli group on finitely many $d$-level systems with no nonidentity scalar. Take the normalized projector onto its common $+1$ space. This includes a pure stabilizer ground state on a sphere. For a chosen pure stabilizer state in a degenerate code, use its full stabilizer, including its logical eigenvalue choices. Define $S_X=\{s\in S:\operatorname{supp}s\subseteq X\}$. Then
$$
  I(A:C\mid B)=\log\left|S_R/(S_{AB}S_{BC})\right|.
$$
Indeed the global normalized projector is $d^{-N}\sum_{s\in S}s$, as every nonscalar Pauli has trace zero. Tracing away the complement gives $d^{-|X|}\sum_{s\in S_X}s|_X$, whose nonzero spectrum is uniform with rank $d^{|X|}/|S_X|$. The four volume terms cancel. The group identity $|S_{AB}S_{BC}|=|S_{AB}||S_{BC}|/|S_B|$ then gives the formula. The same proof works directly with planar vacuum local marginals when they are the corresponding local stabilizer projectors. Mixed states with arbitrary logical coherences require a separate calculation. [Han et al., Appendix B](https://arxiv.org/html/2604.27053v1)

For example, identify finitely many annular Pauli products $w_j$ with putative winding classes and orders $n_j$. Check that they generate $S_R$ together with $S_{AB},S_{BC}$, that $w_j^{n_j}\in S_{AB}S_{BC}$, and that no product $\prod_j w_j^{k_j}$ with $0\leq k_j<n_j$ belongs to that subgroup except the all-zero tuple. Then the index is $\prod_j n_j$. If it is $\mathcal D^2$, the estimator is exact. One can perform each check on generator exponents modulo $d$ using finite subgroup enumeration or integer Smith normal form. On exponent labels the stabilizer embeds injectively since its only scalar is identity. Composite dimensions can give elements with orders strictly below $d$. In the three-site $d=4$ unit test the two nontrivial independent generators in the quotient each have order two. This tests the algebraic formula on a small state; the two-dimensional $G=\mathbb Z_4$ quantum-double example tests the physical entropy separately. [Algebraic check](verify_certificates.py) · [Graph check](verify_group.py)

## A positive-operator condition, including non-flat spectra

Build a reference on the three regions from commuting positive semidefinite factors $X_{AB},Y_{BC}$ (tensor identities on missing systems are implicit). Define $\sigma=XY/Z$, $Z=\operatorname{Tr}XY>0$. Suppose a projection $P$ commutes with $\sigma$, has weight $p=\operatorname{Tr}(P\sigma)>0$, and the physical annular state is $\rho=P\sigma/p$. These are matrix identities which can be tested on a proposed reference and projector independently of computing $I_\rho$. Write $D_T=D(\rho_T\Vert\sigma_T)$ for quantum relative entropy. Then
$$
 I_\rho(A:C\mid B)=-\log p-D_{AB}-D_{BC}+D_B .
$$
In particular
$$
 \max(D_{AB},D_{BC})\leq -\log p-I_\rho(A:C\mid B)
                              \leq D_{AB}+D_{BC}.
$$
Thus for $p=\mathcal D^{-2}$ equality of the two disk marginals of $\rho$ with those of $\sigma$ is necessary and sufficient **within this reference construction**. If $p\to\mathcal D^{-2}$ and $D_{AB}+D_{BC}\to 0$ along growing rings, the limiting Levin–Wen estimator still equals $\log\mathcal D$. A sufficient finite-size check requiring no matrix logarithms is $\rho_T\leq e^{\epsilon_T}\sigma_T$ on the two disks. Operator monotonicity of the logarithm gives $D_T\leq\epsilon_T$, so the error in $J$ relative to $-\log p$ is at most $\epsilon_{AB}+\epsilon_{BC}$.

*Proof.* First take $X,Y$ positive definite. The normalized marginals on $AB,BC,B$ are respectively $X Y_B/Z,\ X_B Y/Z,\ X_B Y_B/Z$, with $X_B=\operatorname{Tr}_A X,\ Y_B=\operatorname{Tr}_C Y$. Each displayed product is commuting by partial trace of $XY=YX$. It follows by logarithm of each product that $\log\sigma=\log\sigma_{AB}+\log\sigma_{BC}-\log\sigma_B$, with each log embedded on $R$. For any supported $\rho$, taking its expectation gives
$$
 I_\rho=D(\rho\Vert\sigma)-D_{AB}-D_{BC}+D_B .
$$
For singular $X,Y$, replace each by itself plus $\epsilon I$, normalize, and use the same identity with $\rho$ fixed. For clarity, every regularized marginal tends to the corresponding marginal in norm. Simultaneous diagonalization of each commuting pair in the displayed product formulas also diagonalizes its regularizations (the partial traces acquire scalar shifts). On its positive eigenspaces the logarithms thus converge, and $\rho_T$ has support there because $\rho\leq\sigma/p$. This proves the identity in the singular case needed here. On $P\operatorname{supp}\sigma$ one has $\log\rho=\log\sigma-\log p$, so $D(\rho\Vert\sigma)=-\log p$. Monotonicity of relative entropy under partial trace gives $0\leq D_B\leq\min(D_{AB},D_{BC})$, proving both bounds. ∎

The use of a locally indistinguishable mixture with a vacuum sector to obtain the ideal Levin–Wen value is established in the information-convex literature. The finite-size identity above makes the discrepancy explicit for a proposed commuting-factor reference and gives quantitative checks when disk marginals differ. A single finite-dimensional example of the identity carries no claim of two-dimensional topological order. [Shi, Kato & Kim, Proposition 5.1](https://arxiv.org/pdf/1906.09376) · [Hayden, Jozsa, Petz & Winter](https://arxiv.org/abs/quant-ph/0304007)
