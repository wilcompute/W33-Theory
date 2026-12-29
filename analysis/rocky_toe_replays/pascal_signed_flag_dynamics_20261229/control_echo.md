# Exact common-mode work-register phase echo
The shared work ladder in control.md avoids recording intermediate gauge work, but a phase glitch at the compute checkpoint where mediator=a=e is dangerous: exp(iθN_W) acts as exp(iθn0) exp(-iθe), producing a hidden clock phase even if all mediator/erasure checks pass. At θ=2π/3 it is exactly a ternary logical Pauli.

A symmetric sign-switched schedule cancels a coherent common parameter exactly. For each compute prefix k=1,...,d, pair it with the corresponding reversed uncompute prefix. Both have the same mediator value a_k since reflections are involutions. With initial battery level n0 and final logical work w=x0-[2e-x0]_3, paired battery levels are n_pre=n0-a_k and n_post=n0+w-a_k. For arbitrary phase angles α_k before and β_k after, the total phase exponent is exactly

    n0 Σ_k(α_k+β_k) + w Σ_k β_k − Σ_k(α_k+β_k) a_k.

First term is battery-only, second depends on logical work, third can reveal intermediate gauge. Choose α_k=σ_k θ and β_k=−σ_k θ, with σ alternating ±1. Since d=2^l is even for l≥1, Σσ=0, and all three terms vanish identically. The common unknown θ cancels on every computational/gauge path and arbitrary battery superposition. This requires physically supplied sign-switch control of the phase perturbation, equally matched checkpoint exposure, and no unmodeled intervening operations. It does not cancel arbitrary independent phase faults or unknown systematic tick offset. With α+β=0 but unbalanced sign sum, a pure logical work phase remains and may require calibrated compensation. This is coherent common-phase control in the specified discrete kick model, not full noisy circuit-level fault tolerance or autonomous Hamiltonian engineering.

Replay control_echo.mjs: all 756 gauge/logical paths at depths 1 and 2, 2,970 paired-work identities, and 756 arbitrary integer phase-sum identities checked, exact zero echo residual. Uncompensated common phase has multiple path-dependent values.

