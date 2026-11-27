# unit-embeddings

![Masked lapwing](assets/logo.png)

Normalize retrieval embeddings to near-unit length and differentiate a row objective through the normalization.

Inputs in order: x, upstream. Outputs in order: unit, dx.

Import this module into a Blyx program and call fd_unit_embeddings(rows, width) to emit a StableHLO module on standard output. Supply positive fixed dimensions within the documented Flightdeck shape limits.
