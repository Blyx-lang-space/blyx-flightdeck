# centralize-grad

![Spoon-billed sandpiper](assets/logo.png)

Subtract each filter row’s mean gradient and measure its remaining RMS magnitude.

Inputs in order: grad. Outputs in order: centered, rms.

Import this module into a Blyx program and call fd_centralize_grad(rows, width) to emit a StableHLO module on standard output. Supply positive fixed dimensions within the documented Flightdeck shape limits.
