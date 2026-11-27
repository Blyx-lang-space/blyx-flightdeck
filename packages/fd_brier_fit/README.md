# brier-fit

![Tufted puffin](assets/logo.png)

Score binary probability calibration from logits with the Brier loss and its chain-rule gradient.

Inputs in order: x, target. Outputs in order: loss, grad.

Import this module into a Blyx program and call fd_brier_fit(rows, width) to emit a StableHLO module on standard output. Supply positive fixed dimensions within the documented Flightdeck shape limits.
