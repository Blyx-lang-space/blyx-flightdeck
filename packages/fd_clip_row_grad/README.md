# clip-row-grad

![Hooded merganser drake](assets/logo.png)

Clip each gradient row to a supplied positive L2 bound. Repeat the same bound across features in a row.

Inputs in order: grad, bound. Outputs in order: clipped, norm.

Import this module into a Blyx program and call fd_clip_row_grad(rows, width) to emit a StableHLO module on standard output. Supply positive fixed dimensions within the documented Flightdeck shape limits.
