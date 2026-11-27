# residual-rms

![Brolga crane](assets/logo.png)

Fuse a residual addition with pre-normalization and return the combined residual stream and scaled output.

Inputs in order: x, residual, gain. Outputs in order: stream, normalized.

Import this module into a Blyx program and call fd_residual_rms(rows, width) to emit a StableHLO module on standard output. Supply positive fixed dimensions within the documented Flightdeck shape limits.
