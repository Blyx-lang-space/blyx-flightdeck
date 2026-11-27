# layernorm-backward

![White-winged crossbill](assets/logo.png)

Normalize each embedding row, add affine gain and bias, and propagate an upstream derivative. Sum gain contributions across rows externally.

Inputs in order: x, gain, bias, upstream. Outputs in order: y, dx, dg.

Import this module into a Blyx program and call fd_layernorm_backward(rows, width) to emit a StableHLO module on standard output. Supply positive fixed dimensions within the documented Flightdeck shape limits.
