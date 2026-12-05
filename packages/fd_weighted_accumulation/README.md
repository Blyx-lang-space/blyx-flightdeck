# weighted-accumulation

![American bittern](assets/logo.png)

Merge two per-example mean gradients using their counts, then emit the merged mean and new count. Nonnegative counts are row constants.

Inputs in order: first, second, count1, count2. Outputs in order: merged, count.

Import this module into a Blyx program and call fd_weighted_accumulation(rows, width) to emit a StableHLO module on standard output. Supply positive fixed dimensions within the documented Flightdeck shape limits.

<!-- blyx-installation-check -->
## Check the installation

After extracting the Nest archive, run this command from the directory containing `vendor/`. The check uses the Blyx 0.2.3 general native toolchain.

```sh
blyxc native-run vendor/fd_weighted_accumulation/verify_install.blyx
```

On success it prints `fd_weighted_accumulation: installation checks passed` and exits with status 0. A failure prints its check number and description on standard error and exits with status 1. The cases exercise the graph signature, an operation, result tensors and shape errors.

To call the 7 checks from your own Blyx test program, import `vendor::fd_weighted_accumulation::verification` and call `fd_weighted_accumulation_verify_install()`. The function returns zero on success or the first failed check number. Pass the number to `fd_weighted_accumulation_check_name(code)` to retrieve the description.

Call `fd_weighted_accumulation_graph(rows, width)` to get the emitted StableHLO as a string, including its final newline. Both dimensions must be between 1 and 1,048,576 inclusive. An out-of-range dimension returns an empty string. The streaming API `fd_weighted_accumulation(rows, width)` remains available.

The [Blyx framework editor source](https://github.com/Rahulchaube1/blyxxxx/tree/framework-editors-2026.12/editors/frameworks) also documents the editor editions.

<!-- /blyx-installation-check -->

<!-- blyx-batch-api -->
## Compile several fixed shapes together

Import `vendor::fd_weighted_accumulation::batch` and pass a Blyx argument list of shape strings to `fd_weighted_accumulation_shape_bundle(shapes)`. For instance, `2x3`, `1x4`, `2x3` yields one StableHLO module with entries `@main_2x3` and `@main_1x4` in that order. Each entry has the same tensors and computation as the corresponding `fd_weighted_accumulation_graph(rows, width)` module. Repeated shapes share an entry. A dimension must be a canonical decimal between 1 and 1,048,576. Empty lists and invalid shapes return an empty string.

From the extracted Nest package, run `blyxc native-run vendor/fd_weighted_accumulation/batch_cli.blyx -- 2x3 1x4 2x3 > model.mlir`. A successful call writes the complete module. An invalid request exits with status 2 and writes its diagnostic to standard error.

<!-- blyx-window-api -->
## Budget graph inputs and outputs

Import `vendor::fd_weighted_accumulation::window`. At a shape of 2 × 3, this graph has 4 FP32 input tensor(s) and 2 FP32 result tensor(s). `fd_weighted_accumulation_io_bytes(2, 3)` reports 96 input bytes, 48 output bytes and 144 bytes in total. Shape dimensions range from 1 to 1,048,576.

Pass a list of canonical shapes and a per-entry byte ceiling to `fd_weighted_accumulation_budget_bundle(shapes, max_io_bytes)`. An invalid shape or any entry above the ceiling yields an empty string before export. An accepted bundle is byte-identical to the normal multi-shape graph. The count describes the public function signature. Device peak memory also depends on intermediate buffers, aliasing, the backend and the execution schedule.

## Measure a batch of graph shapes

Import `vendor::fd_weighted_accumulation::window` and call `fd_weighted_accumulation_peak_io_bytes(shapes)` to find the largest logical input-plus-output footprint of independently executed shapes before emitting MLIR. The function returns bytes, or −1 for an empty list or invalid shape. Runtime temporaries and allocator overhead are outside this estimate.
