# reglu-backward

![Bali myna](assets/logo.png)

Route feed-forward activations through a ReLU gate. At a zero gate choose the zero subgradient.

Inputs in order: x, gate, upstream. Outputs in order: y, dx, dg.

Import this module into a Blyx program and call fd_reglu_backward(rows, width) to emit a StableHLO module on standard output. Supply positive fixed dimensions within the documented Flightdeck shape limits.
