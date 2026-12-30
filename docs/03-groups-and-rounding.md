# 3. Groups of contracts and exact rounding

Chapter 2 ends with the month's totals of attributable acquisition costs and attributable maintenance costs. This chapter spreads them over the
groups of contracts, which is the level at which IFRS 17 measures the Contractual Service Margin, and shows why no
split ever gains or loses a cent.

## 3.1 Stage 3: unit of account (`allocator.allocate_to_groups`)

With $$Y^{\text{acq}}$$ and $$Y^{\text{mnt}}$$ the month's attributable totals, $$n_g$$ the new
business of group $$g$$ and $$m_g$$ its policies in force,

$$
Y_g^{\text{acq}} = Y^{\text{acq}}\frac{n_g}{\sum_{g'}n_{g'}},\qquad
Y_g^{\text{mnt}} = Y^{\text{mnt}}\frac{m_g}{\sum_{g'}m_{g'}} .
$$

Only the current-year cohort has new business, so attributable acquisition costs reach only the groups
being written, consistent with allocating insurance acquisition cash flows to the groups
they relate to. Production use would add the B35A–B35D treatment of cash flows that relate
to expected renewals; the synthetic insurer has none.

## 3.2 Exact rounding (`allocator.split_exact`)

Every split of an amount $$T$$ (in cents) over non-negative weights $$w_i$$ uses the largest
remainder method:

1. $$q_i = T\,w_i/\sum_j w_j$$, kept as an exact `Decimal`;
2. $$f_i=\lfloor q_i\rfloor$$ cents;
3. the $$T-\sum_i f_i$$ remaining cents go one each to the largest $$q_i-f_i$$, ties broken by
   name.

Hence $$\sum_i f_i = T$$ exactly and $$|f_i-q_i|<1$$ cent for every $$i$$. No float ever touches
an amount: inputs are parsed from text into `Decimal`, and `numpy` is used with
`dtype=object` so matrix products stay exact.

## 3.3 What the rounding guarantees

Every split in the engine goes through `split_exact`: the Stage 1 cascade, the Stage 2 keys and the Stage 3 allocation
to groups. Each one returns exactly the amount it was given, so the whole chain does too. The five reconciliations of
[section 6.2](06-ai-governance-controls.md) check this on every run, with a tolerance of zero.
