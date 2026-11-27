# gradient-conflict

![Western osprey](assets/logo.png)

Project one task gradient away from a conflicting task gradient. Output the projected gradient and original row dot product.

Inputs in order: first, second. Outputs in order: projected, dot.

Import this module into a Blyx program and call fd_gradient_conflict(rows, width) to emit a StableHLO module on standard output. Supply positive fixed dimensions within the documented Flightdeck shape limits.
