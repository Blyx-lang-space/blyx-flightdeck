# geglu-backward

![Red-whiskered bulbul](assets/logo.png)

Use a tanh-approximate GELU gate and propagate both value and gate derivatives.

Inputs in order: x, gate, upstream. Outputs in order: y, dx, dg.

Import this module into a Blyx program and call fd_geglu_backward(rows, width) to emit a StableHLO module on standard output. Supply positive fixed dimensions within the documented Flightdeck shape limits.
