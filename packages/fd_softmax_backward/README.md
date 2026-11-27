# softmax-backward

![Northern carmine bee-eater](assets/logo.png)

Normalize attention scores along each row and compute the softmax vector-Jacobian product.

Inputs in order: x, upstream. Outputs in order: p, dx.

Import this module into a Blyx program and call fd_softmax_backward(rows, width) to emit a StableHLO module on standard output. Supply positive fixed dimensions within the documented Flightdeck shape limits.
