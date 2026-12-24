# Earlier results and the scope of the claims

The paper studies Gaussian location mixtures with fixed dimension, common covariance and mixing distributions supported on a fixed cube. Its central claim is a common asymptotic formula for covering entropy, weakly proper kernel-score encoding and sequential log loss. The comparison below follows the results and versions identified in “Relation to earlier work.”

## Gaussian mixture approximation and entropy

[Ma, Wu and Yang](https://arxiv.org/abs/2404.08913v2), Propositions 5–6 and Lemma 13, give multivariate finite approximation bounds and a univariate global uniform entropy upper bound. Their approximation problem permits the choice of mixing weights.

[Jiang](https://arxiv.org/abs/2610.01088v1), Assumption 1 and Lemma 7, equations (35)–(37), gives a global Hellinger cover with simultaneous log-density control on a growing ball. For fixed dimension and compact mixing support, its log cardinality has the unrestricted upper order

$$
\frac{L^{d+1}}{(\log L)^d},
\qquad L=\log(1/\epsilon).
$$


[Doss, Wu, Yang and Zhou](https://doi.org/10.1214/22-AOS2207), Lemma 4.1 and Theorem 4.2, establish local Hellinger covering bounds and moment comparisons through order $2k-1$ for mixtures with at most $k$ components. Their bounds depend on $k$. [Hundrieser and Manole](https://arxiv.org/abs/2610.30109v1) study univariate local bracketing, while [Wang and Li](https://arxiv.org/abs/2611.31728v1) give multivariate local bracketing and entropy integral bounds under their condition $R\ge1$.

The present paper seeks a global equivalent with a specified coefficient and relative error uniform in the component count and prescribed weights. For ordered weights, it assigns each successive group of $d$ position coordinates a penalty of $-\log R_j$, where $R_j=\sum_{i=j}^n w_i$. The earlier bounds described above do not by themselves determine this dependence.

## Divergence comparisons and kernel scores

[Jia, Polyanskiy and Wu](https://proceedings.mlr.press/v195/jia23a.html), Theorems 1 and 21, and [Lee and Ma](https://arxiv.org/abs/2610.25070v1), Theorem 1, provide comparisons involving squared Hellinger distance, relative entropy and chi-square divergence under bounded-support assumptions. [Jung and Gao](https://arxiv.org/abs/2602.03202v3), Theorem 2.1 and Corollary 2.4, give comparisons with total variation involving a diminishing loss in the exponent. The paper uses convolution for its total variation lower bound to control the precision loss across many small tail masses.

[Steinwart and Ziegel](https://arxiv.org/abs/1712.05279), Definition 1.1 and Theorem 1.1, establish the kernel-score embedding identity and its connection to propriety. The encoding problem here additionally requires uniform approximation of the entire loss function with finitely many reports. The paper claims different degree penalties for observations on the mixing cube and on the whole space.

## Expected and individual-sequence prediction

[Jia, Polyanskiy and Wu](https://proceedings.mlr.press/v195/jia23a.html), Definition 10 and Corollary 11, characterize expected sequential relative entropy risk up to multiplicative constants through global entropy under their assumptions. [Haussler and Opper](https://doi.org/10.1214/aos/1030741081), Lemmas 6–7, give finite-sample entropy bounds. The paper explicitly explains how those bounds, together with sharp entropy estimates and stability under changes of radius, yield its expected-loss conclusion.

For individual sequences, [Cesa-Bianchi and Lugosi](https://doi.org/10.1023/A:1010848128995), equation (4) and Theorem 3, use a metric involving uniform differences of conditional log densities. Distinct Gaussian translates have unbounded log-density differences on the whole space. [Grünwald and Mehta](https://proceedings.mlr.press/v98/grunwald19a.html) also impose bounded loss differences in the cited results. The present construction uses centered features, a quadratic correction and projected updates within each cell to obtain a pointwise guarantee.

## Limits of the comparison

These comparisons concern the cited statements and do not establish priority or exhaust the literature. The accompanying finite checks cannot certify the uniform asymptotic claims. The construction also leaves computational costs unresolved, including the enumeration of reachable reports and the precision needed for implementation.
