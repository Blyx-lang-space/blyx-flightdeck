# adaptive-clip

![Red-billed chough](assets/logo.png)

Clip a gradient relative to the parameter-row norm. Supply a positive clipping factor fixed within the row.

Inputs in order: weight, grad, factor. Outputs in order: clipped, scale.

Import this module into a Blyx program and call fd_adaptive_clip(rows, width) to emit a StableHLO module on standard output. Supply positive fixed dimensions within the documented Flightdeck shape limits.
