# swiglu-backward

![Seven-colored tanager](assets/logo.png)

Run a SwiGLU gate and return gradients to both halves of a transformer feed-forward projection.

Inputs in order: x, gate, upstream. Outputs in order: y, dx, dg.

Import this module into a Blyx program and call fd_swiglu_backward(rows, width) to emit a StableHLO module on standard output. Supply positive fixed dimensions within the documented Flightdeck shape limits.
