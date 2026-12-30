# 2. Allocation mathematics

This chapter and the next two state, in mathematical form, everything the engine computes. Each
section names the function that implements it, so a reviewer can check one against
the other. This chapter takes a ledger posting to its IFRS 17 bucket; [chapter 3](03-groups-and-rounding.md) takes
the buckets to the groups of contracts.

## 2.1 Notation

| Symbol | Meaning |
|---|---|
| $$\mathcal{C}$$ | set of cost centres (12 in the synthetic insurer) |
| $$\mathcal{S}=(s_1,\dots,s_k)\subset\mathcal{C}$$ | support centres in step-down order (Facilities, then HR) |
| $$\mathcal{H}\subset\mathcal{C}$$ | hybrid operational centres (IT Cloud, Actuarial & Risk, Legal) |
| $$\mathcal{B}=\{\text{acq},\text{mnt},\text{non}\}$$ | IFRS 17 buckets |
| $$x_p$$ | amount of posting $$p$$, in CHF with two decimals |
| $$d_{s,r}\ge 0$$ | Stage 1 driver of support centre $$s$$ for receiver $$r$$ (m² or FTE) |
| $$\kappa_h\in\Delta^{2}$$ | signed-off key of hybrid centre $$h$$: $$(\kappa_h^{\text{acq}},\kappa_h^{\text{mnt}},\kappa_h^{\text{non}})$$, summing to exactly 1 |
| $$g$$ | group of contracts: product $$\times$$ annual cohort $$\times$$ profitability group |

## 2.2 Stage 0: classification (`allocator.allocate_month`)

Every posting $$p$$ in centre $$c(p)$$ is routed by the first rule that applies:

1. $$c(p)$$ is Tier 1 or Tier 2: the whole amount goes to the centre's fixed bucket.
2. $$c(p)\in\mathcal{S}$$: the amount joins the support pool $$c_{s}$$.
3. $$p$$ has a controller-approved reclassification: it goes to the approved bucket, or
   joins the keyed pool if the decision is `apply_key`.
4. $$c(p)\in\mathcal{H}$$ and the description is vague (`allocator.is_vague`): the
   **conservative default** sends it to `non` and records an exception.
5. Otherwise $$c(p)\in\mathcal{H}$$ and $$p$$ joins the keyed pool of $$c(p)$$.

Rule 4 exists because the two possible errors are not equally bad. An unjustified attributable classification inflates
the fulfilment cash flows and, for attributable acquisition costs, defers expense through the CSM. An unjustified P&L
classification is conservative and visible.

## 2.3 Stage 1: support cascade (`allocator.run_stage1`, `allocator.stage1_matrix`)

Let $$A$$ be the driver-share matrix with $$a_{s,r}=d_{s,r}/\sum_{r'}d_{s,r'}$$. Step-down
order means a support centre never sends cost back to one already cascaded, so the
support-to-support block $$A_{\mathcal{S}\mathcal{S}}$$ is strictly upper triangular.
The pools after receiving from earlier support centres solve

$$
p = c_{\mathcal{S}} + A_{\mathcal{S}\mathcal{S}}^{\top}p
\quad\Longrightarrow\quad
p = \left(I - A_{\mathcal{S}\mathcal{S}}^{\top}\right)^{-1}c_{\mathcal{S}},
$$

and the inverse always exists because $$I-A_{\mathcal{S}\mathcal{S}}^{\top}$$ is unit
triangular. Every other centre then receives

$$
c'_{\mathcal{O}} = c_{\mathcal{O}} + A_{\mathcal{S}\mathcal{O}}^{\top}\,p .
$$

Because each row of $$A$$ sums to 1 and support centres send nothing back,
$$\mathbf{1}^{\top}A_{\mathcal{S}\mathcal{O}}^{\top}p=\mathbf{1}^{\top}c_{\mathcal{S}}$$: the
cascade conserves cost. The engine evaluates the recursion sequentially in the order of
$$\mathcal{S}$$, which is the forward substitution of the triangular system, with exact
cent rounding at each split (section 3.2).

## 2.4 Stage 2: IFRS 17 attribution split

For each $$h\in\mathcal{H}$$, the keyed postings and the cascaded amount $$c'_h$$ are split
with the key live for the month:

$$
y_h^{b} = \kappa_h^{b}\left(\sum_{p\in\text{keyed}(h)}x_p + c'_h\right),\qquad b\in\mathcal{B}.
$$

Cascaded amounts received by Tier 1 and Tier 2 centres take those centres' fixed buckets.
The keys are inputs, owned and signed off by a named person (`schemas.validate_attribution_keys`).
