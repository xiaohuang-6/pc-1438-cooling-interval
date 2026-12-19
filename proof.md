# What can an isothermal transformation curve and a reheating scan certify about a metallic-glass cooling rate?

## Scope

[PC-1438](https://openrsi.foundation/openrsi-physics/#commons/p/PC-1438) asks for the accuracy of different interaction models at predicting critical cooling rates. A useful intermediate test is whether **any** nucleation and growth laws compatible with a simulated isothermal curve could reproduce the cooling and reheating results at the experimental preparation rate. I give the exact interval of compatible cooling rates in one commonly used kinetic description. The interval includes the extra growth of crystals nucleated on the preparatory descent. I give conditional numerical tests at published metallic-alloy scan rates. This does not rank atomistic potentials.

[Wang et al. (2015), Eq. (12) and the following discussion](https://jamming.research.yale.edu/files/papers/asymmetric.pdf) treat cooling and reversed heating integrals and distinguish preparation dependence from intrinsic asymmetry. [Separdar and Zanotto (2025), isothermal and non-isothermal JMAK section](https://www.sciencedirect.com/science/article/pii/S0927025625003520) give the standard non-isothermal transformed-fraction formula in an MD study of ZnSe. The forward law and preparation effect are established. The contribution here is an inverse result over the entire class of positive kinetic functions at fixed isothermal data, with sharpness proved constructively.

## Measurement model

Consider a fixed temperature interval $[T_0,T_1]$ in increasing temperature order. Assume homogeneous Poisson nucleation attempts with intensity $J(T)>0$ per volume and time and isotropic interface speed $U(T)>0$, both continuous, local in temperature and independent of history. Start without crystals at $T_1$. Grow each nucleus from zero radius without remelting until the readout. For the reheating scan first traverse the interval downward at speed $P$, then immediately traverse it upward at speed $H$, retaining the nuclei. The upper endpoint must precede dissolution in this model. A freeze outside the active window is equivalent if both rates vanish there.

For a point in the bulk, the union of spheres covers it with probability $1-\exp(-Y)$, where
$$
 Y=b\int J(T(t))\left(\int_t^{t_f}U(T(s))\,ds\right)^3dt,\qquad b=4\pi/3 .
$$
Indeed the number of attempts that would cover the point is Poisson with this mean. Any attempt already inside another sphere remains inside it. Hence suppressing such attempts leaves coverage unchanged. This also gives the expected crystalline volume fraction. Use a cooling threshold $f_c\in(0,1)$, $D=-\log(1-f_c)$, and a final reheating threshold $f_h$ with $D_h=-\log(1-f_h)=dD$, $d>0$. The equal-dose case has $d=1$. A detector for the extra transformation relative to the surviving volume requires a modification given below.

Let $\tau(T)$ be the isothermal time to $f_c$ starting fresh. Write
$$
 a(T)=1/\tau(T)=\left(\frac{b J(T)U(T)^3}{4D}\right)^{1/4},
 \qquad A=\int_{T_0}^{T_1}a(T)\,dT .
$$
Thus $A$ has the units of a scan rate. This is a fixed-fraction time, distinct from the first-nucleus waiting time, a heat-flow peak or a fitted incubation time. Fix the entire function $a$. The unknown is the critical cooling rate $C$ for a fresh downward ramp. We know a reheating rate $H$ reaching its prescribed threshold at the end of the two traversals.

## The interval theorem

Set
$$
 W(x)=\frac1P\left(\frac{x}{P}+\frac1H\right)^3+
       \frac{(1-x)^3}{H^4},\qquad B=\frac{d}{4A^4}.
$$
For $\lambda>-W(1)$ define
$$
 k_\lambda(x)=W(x)+\lambda x^3,\qquad
 Z_\lambda=\int_0^1 k_\lambda^{-1/3}\,dx,\qquad
 p_\lambda=k_\lambda^{-1/3}/Z_\lambda,
$$
$$
 M_\lambda=\int_0^1 W p_\lambda^4\,dx,\qquad
 V_\lambda=\int_0^1 x^3 p_\lambda^4\,dx .
$$

* If $B<M_0$, no kinetic functions fit the reheating scan. If $B=M_0$, the only possible cooling rate is $A(4V_0)^{1/4}$.
* If $B>M_0$, there are exactly two roots $\lambda_-<0<\lambda_+$ of $M_\lambda=B$. The **exact range** is
$$
 A(4V_{\lambda_+})^{1/4}\ \le C\le\
 A(4V_{\lambda_-})^{1/4}.
$$
Every value, including both endpoints, is attained for the same full isothermal curve. The integrated growth $G=\int U(T)\,dT$ can also be fixed to any positive number in the bulk formula. A fixed $G$ and finite box must respect the radius condition below.

### Reduction to two moments

Use normalized cumulative growth $x(T)=\int_{T_0}^T U(s)\,ds/G$. Define $p$ by $p(x)\,dx=a(T)\,dT/A$. It is a positive continuous density. Conversely, for any such density solve
$$
 \int_0^{x(T)}p(z)\,dz=\frac1A\int_{T_0}^T a(s)\,ds,\qquad
 U(T)=\frac{G a(T)}{A p(x(T))},\qquad J(T)=\frac{4D a(T)^4}{b U(T)^3}.
$$
This reconstructs the specified curve and growth integral. We have $bJ(T)\,dT=4D A^4 p(x)^4 dx/G^3$.

On fresh cooling at rate $C$, a nucleus born at $x$ has final radius $Gx/C$. On the two traversals those born on cooling finish with radius $G(x/P+1/H)$ and those born on reheating with $G(1-x)/H$. The time elements contribute the extra inverse rates. Consequently
$$
 \frac{C^4}{4A^4}=\int_0^1 x^3p^4\,dx=V,\qquad
 B=\int_0^1 W p^4\,dx=M.
$$
The fresh cooling dose scales as $C^{-4}$ when the scan rate varies, and the final two-traversal dose strictly decreases with $H$. The latter is larger than the dose after preparation for every finite $H$.

### Sharp bounds and roots

For $x>0$, $W(x)/x^3$ decreases strictly from infinity to $W(1)$, with strictly negative derivative at 1. Thus $k_\lambda$ is strictly positive. Hölder's inequality gives
$$
 M+\lambda V=\int k_\lambda p^4\,dx \ \ge\
 F(\lambda):=Z_\lambda^{-3},
$$
with equality exactly for $p=p_\lambda$. Differentiating under the integral gives $F'=V_\lambda$ and $M_\lambda=F-\lambda F'$. With $L=x^3/k_\lambda$, differentiation once more gives
$$
 F''=-\tfrac43 F\,\operatorname{Var}_{p_\lambda}(L)<0.
$$
Here the variance uses probability density $p_\lambda$, since $Z'_\lambda/Z_\lambda=-\mathbb E_{p_\lambda}L/3$. Therefore $M_\lambda'=-\lambda F''$ and $M_0=F(0)$ is the minimum.

As $\lambda\downarrow-W(1)$ the limiting kernel vanishes linearly at 1. The integral defining $Z$ remains finite whereas $\int W k^{-4/3}$ diverges, by monotone convergence. As $\lambda\to+\infty$, strict positive lower and upper bounds on $W$ imply $Z=O(\lambda^{-1/3}\log\lambda)$ by splitting at $\lambda^{-1/3}$. On the left subinterval $\int Wk^{-4/3}$ is at least a positive constant times $\lambda^{-1/3}$. Hence $M_\lambda\to\infty$ also on this side. This proves the root assertions. Substituting the roots into the Hölder inequality proves both bounds, with equality at the respective densities.

### Filling the interval

For an interior target $V$, mix the two extremal fourth powers linearly to obtain $w>0$ with moments $(M,V)=(B,V)$. Strict concavity gives $\int w^{1/4}>1$. To obtain the reverse inequality with the same moments, observe $0<V/B<1/W(1)$. Take two nonnegative continuous bumps of unit integral very close to 0 and 1. Their moment ratios $\int x^3 w/\int Ww$ straddle $V/B$. Add a sufficiently small positive constant background and choose the two positive bump coefficients by the two linear moment equations on the residual moments. As the supports shrink the coefficients stay bounded because the two limiting moment columns $(W(0),0)$ and $(W(1),1)$ are independent. Each unit bump contributes at most its support length to the power $3/4$ to the integral of the fourth root, by Hölder. Thus the new fourth-root integral can be made less than one. Linear interpolation between these two positive functions preserves both moments and crosses one in fourth-root integral. Taking the fourth root and using the reconstruction finishes the proof.

### What the preparatory scan buys

If reheating starts fresh, replace $W$ by $(1-x)^3/H^4$. The first moment $M=B$ then gives **no finite upper bound** on $C$, even with $a(T)$ and $G$ fixed. Indeed for each $\lambda>0$ the same Hölder argument applies. As $\lambda\downarrow0$, $Z$ diverges logarithmically by comparison with $((1-x)^3+\lambda)^{-1/3}$ near 1, so $0<M_\lambda\le F\to0$. The large-positive-$\lambda$ estimate above still holds using a lower bound on $W$ only near 0 and $\lambda x^3$ away from 0. Thus the positive root always gives a sharp lower bound. For the absence of an upper bound, put $y=1-x$ and choose two continuous probability densities $g_i(y)$ with $g_i(1)=0$ and $H^{-4}\int y^3g_i^4\,dy$ strictly straddling $B$. Take the positive-root extremizers for $B/2$ and $2B$ as functions of $y$, taper them on a small interval next to 1, and renormalize. For $0<t<1$, compress each to $g_i(y/t)/t$ on $[0,t]$ and zero elsewhere. This leaves the weighted fourth moment unchanged. Mix each with a sufficiently small fraction of the uniform density to make it strictly positive, preserving strict straddling by continuity. Choose that fraction below $1/2$. Interpolate between the two resulting densities to hit $B$. At least half the mass lies on $[0,t]$, hence $V\ge(1-t)^3/(16t^3)$ by Hölder. Let $t$ tend to zero.

## A conditional test using AMZ4 scan rates

[Sohrabi et al., Figs. 1 and 2 and accompanying text](https://www.sciencedirect.com/science/article/pii/S135964622100141X) report about $C_0=2500$ K/s on cooling and $H=45000$ K/s on heating after preparation at $P=10000$ K/s for industrial-grade AMZ4. They infer a self-doped glass with quenched-in nuclei. They use calorimetric signals, including subsequent heating to assess the preceding cooling. They also discuss distinct melting peaks. They do **not** supply a common calibrated transformed-fraction cutoff for this calculation. These rates set a conditional test of a kinetic interpretation. No dose equality, absence of melting or agreement with a potential is inferred from the experiment.

Suppose a candidate explanation requires $C\le C_0$ and the final transformed dose on the two traversals at $P,H$ to be at most $dD$. For any $\eta>0$,
$$
 A\le C_0\left[\frac{1+\eta d}{4}
 \left(\int_0^1 [x^3+\eta C_0^4 W(x)]^{-1/3}\,dx\right)^3\right]^{1/4}.
$$
This follows by adding the two moment upper bounds and applying Hölder. It also works if extra nonnegative transformation is present on heating provided the displayed kinetic contribution remains a lower bound on total dose. At the above nominal rates, assuming $d=1$, the following are conservative strict ceilings on $A$ in K/s. The verifier uses integer upper sums.

| Interpretation | Weight $\eta$ | Ceiling |
| --- | ---: | ---: |
| Retain cooling nuclei and read total final fraction | 0.319 | 5805 |
| Read only the fraction transformed on heating relative to material left untransformed after preparation | 0.317 | 5807 |
| Fresh heating contribution only | 0.236 | 6416 |

In the second row subtract $x^3/P^4$ from $W$, since the measured fraction would be $1-\exp[-(Y_{\rm final}-Y_{\rm prep})]$. In the last row omit the full preparatory term. These alternatives concern different observables. For a fixed detector and a desired multiplicative cooling tolerance $q\ge1$, substitute $q C_0$ for $C_0$ in the formula and keep the actual $P,H$. The ceiling with retained nuclei is below 9588 K/s even if $q=2$ and heating is evaluated at 50000 K/s, for equal doses. A computed $A$ exceeding the appropriate ceiling excludes that combination of model outputs and kinetic assumptions. Passing a ceiling alone cannot certify agreement.

For scale, taking a **hypothetical** $A=5000$ K/s with the nominal preparation and heating rates at equal doses gives a compatible cooling interval of approximately $2059$ to $8562$ K/s. This is a numerical illustration of the theorem, independent of the detailed shape of the positive isothermal curve.

## Finite samples and limitations

For a periodic cube of side $L$ the mean-fraction calculation holds exactly if the maximum radius is below $L/2$. Check $G/C$ and $G(1/P+1/H)$ for the ramps, and $U(T)\tau(T)$ for the isothermal curve if measured in the same box. At fixed box size and any fixed constructed witness these radii can all be made small by decreasing $G$, holding $a,p$ fixed. This freedom is lost if $G$ is independently measured.

If the readout is instead a single-sample volume fraction $X$ and every final radius is at most $R<L/2$, points further than $2R$ apart depend on disjoint Poisson attempts. Any two coverage indicators have covariance at most $1/4$. Integrating over pairs yields $\operatorname{Var}X\le\min(1/4,8\pi R^3/(3L^3))$. For a specified confidence one may test the two sides of a threshold with a buffer $\epsilon$ on mean fraction and bound either error probability by $\operatorname{Var}X/\epsilon^2$. This is a conservative finite-size statement, not an identification of the mean with a single-sample median threshold.

The result is conditional on the homogeneous kinetic law. Transient nucleation, finite initial radii, evolving phase populations, heterogeneous nucleation, diffusion-controlled growth, dissolution, structural relaxation, free boundaries and temperature gradients can invalidate it. The theorem concerns positive kinetic functions, with no assertion that the extremizers come from a particular force-field family. Matched measurements and atomistic predictions of the relevant kinetics are still required for the force-model comparison in PC-1438.
