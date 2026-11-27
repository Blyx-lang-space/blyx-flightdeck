# pseudo-huber

![Plum-headed parakeet](assets/logo.png)

Use a smooth robust regression objective and its bounded influence function with scale one.

Inputs in order: x, target. Outputs in order: loss, grad.

Import this module into a Blyx program and call fd_pseudo_huber(rows, width) to emit a StableHLO module on standard output. Supply positive fixed dimensions within the documented Flightdeck shape limits.
