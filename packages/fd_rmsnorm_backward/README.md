# rmsnorm-backward

![Albert's lyrebird](assets/logo.png)

Apply row RMS normalization with per-feature gain and return the input gradient and per-row gain contribution.

Inputs in order: x, gain, upstream. Outputs in order: y, dx, dg.

Import this module into a Blyx program and call fd_rmsnorm_backward(rows, width) to emit a StableHLO module on standard output. Supply positive fixed dimensions within the documented Flightdeck shape limits.
