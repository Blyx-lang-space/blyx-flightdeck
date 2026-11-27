# error-feedback

![Long-tailed skua](assets/logo.png)

Compress a gradient to one sign and one row scale and carry the untransmitted residual to the next step.

Inputs in order: grad, residual. Outputs in order: sent, carry, scale.

Import this module into a Blyx program and call fd_error_feedback(rows, width) to emit a StableHLO module on standard output. Supply positive fixed dimensions within the documented Flightdeck shape limits.
