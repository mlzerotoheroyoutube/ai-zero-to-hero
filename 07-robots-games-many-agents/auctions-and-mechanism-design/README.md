# Auctions and Mechanism Design

**Level:** Advanced  ·  **Stage 7:** Robots, Games & Many Agents

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

🗺️ **Where it sits:** Classic AI and economics, outside machine learning: mechanisms are designed by proof, and nothing in them is learned from data, though "automated mechanism design" uses optimisation and, more recently, neural networks to search for good rules.

> Game theory asks "given these rules, what will rational players do?" Mechanism design flips it: "what rules should I write so that self-interested players, each with private information, end up producing the outcome I want?" Auctions are the most famous mechanisms. The star result is the Vickrey (second-price) auction, where telling the truth about your value is always your best move, and its generalisation VCG. For AI, mechanisms are how you get honest information and good allocations out of agents you don't control.

## The intuition
Your school is auctioning one signed football for charity. Three students want it. Privately, Ana would pay up to $40, Ben up to $55, and Cal up to $70. Nobody knows anyone else's number.

**Version 1, sealed first-price:** everyone writes a bid on paper, highest bid wins and pays their bid. Cal thinks, "If I bid $70 and win, I've paid exactly what it's worth to me. Zero gain." So he bids less, maybe $58. But how much less? He has to guess what the others will bid. Everybody's guessing, and someone who bids too low loses a ball they'd have happily paid for.

**Version 2, sealed second-price:** highest bid wins, but pays the *second*-highest bid. Now something magical happens. Cal bids his true $70. Ben bids $55, Ana $40. Cal wins and pays $55.

Why is bidding your true value the best move here? Look at it from Cal's side:

- If he bids *more* than $70, say $90, he only changes the result when someone else bids between $70 and $90. Then he wins but pays more than $70. Bad.
- If he bids *less*, say $50, he only changes the result when the second-highest bid is between $50 and $70. Then he loses a ball he could've bought for under $70. Also bad.

Bidding exactly $70 is never worse, whatever the others do. Nobody has to guess, nobody has to spy. The rule itself makes honesty the smart strategy. That's the idea behind **mechanism design**: write the rules so that selfish players end up doing what you want.

This is a big part of why online ad auctions, radio spectrum sales and even kidney exchanges run on carefully designed rules rather than "highest bidder pays whatever".

## Core notes
- **Mechanism design = reverse game theory:** choose rules so the equilibrium of the induced game gives the outcome you want.
- **Private information** is the core difficulty: each agent knows its own value; you don't.
- **Revelation principle:** WLOG look at direct mechanisms where agents just report their type truthfully.
- **Truthful (DSIC / strategy-proof):** reporting your true value is a dominant strategy.
- **Four standard single-item auctions:** English (ascending), Dutch (descending), first-price sealed, second-price sealed (Vickrey).
- English ≈ second-price (with private values); Dutch ≡ first-price (strategically equivalent).
- **First-price:** shade your bid. Symmetric equilibrium with $n$ bidders and $U[0,1]$ values: $b(v)=\frac{n-1}{n}v$.
- **Revenue equivalence:** under symmetric independent private values, all four raise the same expected revenue.
- **VCG:** efficient and truthful for any allocation problem; you pay the harm you cause others.
- **Myerson:** optimal revenue uses virtual values and a reserve price; for $U[0,1]$ the reserve is 0.5.
- **Impossibility results** (Gibbard-Satterthwaite, Myerson-Satterthwaite) say you can't have everything; good design picks which property to give up.

## The math
**Second-price truthfulness.** Let $b^\star=\max_{j\ne i}b_j$. Bidder $i$'s utility from bid $b_i$ is
$$
u_i=\begin{cases}v_i-b^\star & b_i>b^\star\\ 0 & b_i<b^\star\end{cases}
$$
which depends on $b_i$ only through whether $i$ wins. Winning is good iff $v_i>b^\star$, which $b_i=v_i$ achieves exactly. Hence truth is weakly dominant.

**First-price equilibrium** ($n$ bidders, i.i.d. $U[0,1]$). Guess $b(v)=\alpha v$. Bidder with value $v$ bidding $b$ wins with probability $(b/\alpha)^{n-1}$, so maximises $(v-b)(b/\alpha)^{n-1}$. The first-order condition gives $b=\frac{n-1}{n}v$.

**Revenue equivalence check.** Expected revenue of both:
$$
\mathbb{E}[v_{(2)}]=\frac{n-1}{n+1},\qquad \mathbb{E}\Big[\tfrac{n-1}{n}v_{(1)}\Big]=\frac{n-1}{n}\cdot\frac{n}{n+1}=\frac{n-1}{n+1}.
$$

**VCG.** Choose $x^{*}=\arg\max_x\sum_jv_j(x)$ and charge
$$
p_i=\max_{x}\sum_{j\ne i}v_j(x)\ -\ \sum_{j\ne i}v_j(x^{*}),
$$
the welfare others lose because $i$ is present. For one item this is exactly the second-highest bid.

**Myerson.** Expected revenue equals expected virtual surplus:
$$
\mathbb{E}\Big[\sum_ip_i\Big]=\mathbb{E}\Big[\sum_i\phi_i(v_i)\,x_i(v)\Big],\qquad \phi(v)=v-\frac{1-F(v)}{f(v)} .
$$
For $U[0,1]$, $\phi(v)=2v-1$, so allocate only if $v\ge\tfrac12$: the optimal reserve is $0.5$ regardless of $n$.

## Run the code
```bash
pip install numpy
python auctions_and_mechanism_design.py
```

## Check yourself
<details><summary>Prove that truthful bidding is a dominant strategy in a second-price auction.</summary>

Fix everyone else's bids and let $b^\star$ be the highest of them. Your payment if you win is $b^\star$, which you don't control; your bid only decides whether you win. Winning gives $v-b^\star$, losing gives 0. So you want to win exactly when $v>b^\star$. Bidding $v$ achieves that for every $b^\star$. Overbidding adds wins only where $b^\star>v$ (negative utility); underbidding adds losses only where $b^\star<v$ (forgoing positive utility). Neither helps for any $b^\star$, so truth is weakly dominant.
</details>

<details><summary>What does revenue equivalence say, and when does it fail?</summary>

Under risk-neutral bidders with independent private values from a common distribution, any auction that gives the item to the highest bidder in equilibrium and gives zero to the lowest type earns the same expected revenue. So first-price, second-price, English and Dutch tie. It fails with risk-averse bidders (first-price earns more, since they bid more to reduce the risk of losing), asymmetric bidders, correlated or common values (English auctions reveal information and earn more, per Milgrom and Weber, 1982), and budget constraints.
</details>

<details><summary>Explain VCG payments and why VCG is rarely used for spectrum auctions.</summary>

VCG picks the welfare-maximising allocation and charges each winner the drop in everyone else's welfare caused by their presence, which makes truth-telling dominant. In combinatorial settings with complementary goods, VCG revenue can be very low, even zero, and can fall when bidders are added. It's vulnerable to collusion and shill bidders, and the welfare maximisation is NP-hard for bundles, while approximate solutions break truthfulness. Regulators instead used ascending clock and simultaneous multiple-round auctions.
</details>

<details><summary>Why does Myerson's optimal auction use a reserve price, and what is it for uniform values?</summary>

Revenue equals the expected virtual value of the winner, $\phi(v)=v-(1-F(v))/f(v)$. Selling to a bidder with negative virtual value lowers expected revenue, because the threat of not selling lets you charge higher-value bidders more. So the seller refuses to sell below $\phi^{-1}(0)$. For $U[0,1]$, $\phi(v)=2v-1$, giving reserve $0.5$, independent of the number of bidders.
</details>

<details><summary>Where does machine learning come into mechanism design?</summary>

The classic theory involves no learning: mechanisms are derived and proved. Learning enters in three places. Automated mechanism design optimises a mechanism for a given prior (Conitzer and Sandholm). Neural networks like RegretNet approximate optimal multi-item auctions, where no closed form is known, by training with a regret penalty for incentive violations. And in practice, priors and reserve prices are often estimated from past bid data, which is a statistics problem sitting next to the mechanism.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.