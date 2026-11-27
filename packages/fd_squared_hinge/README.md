# squared-hinge

![Northern goshawk](assets/logo.png)

Train a margin classifier with labels minus one or plus one and a squared margin deficit.

Inputs in order: x, label. Outputs in order: loss, grad.

Import this module into a Blyx program and call fd_squared_hinge(rows, width) to emit a StableHLO module on standard output. Supply positive fixed dimensions within the documented Flightdeck shape limits.
