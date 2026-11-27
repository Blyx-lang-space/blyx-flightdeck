# glu-backward

![Indian pitta](assets/logo.png)

Apply a sigmoid gate and return both activation and gate gradients for a gated linear unit.

Inputs in order: x, gate, upstream. Outputs in order: y, dx, dg.

Import this module into a Blyx program and call fd_glu_backward(rows, width) to emit a StableHLO module on standard output. Supply positive fixed dimensions within the documented Flightdeck shape limits.
