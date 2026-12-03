# logsoftmax-backward

![Spangled drongo](assets/logo.png)

Compute stable log probabilities and propagate an upstream derivative through row log-softmax.

Inputs in order: x, upstream. Outputs in order: logp, dx.

Import this module into a Blyx program and call fd_logsoftmax_backward(rows, width) to emit a StableHLO module on standard output. Supply positive fixed dimensions within the documented Flightdeck shape limits.

<!-- blyx-installation-check -->
## Check the installation

After extracting the Nest archive, run this command from the directory containing `vendor/`. The check uses the Blyx 0.2.3 general native toolchain.

```sh
blyxc native-run vendor/fd_logsoftmax_backward/verify_install.blyx
```

On success it prints `fd_logsoftmax_backward: installation checks passed` and exits with status 0. A failure prints its check number and description on standard error and exits with status 1. The cases exercise the graph signature, an operation, result tensors and shape errors.

To call the 7 checks from your own Blyx test program, import `vendor::fd_logsoftmax_backward::verification` and call `fd_logsoftmax_backward_verify_install()`. The function returns zero on success or the first failed check number. Pass the number to `fd_logsoftmax_backward_check_name(code)` to retrieve the description.

Call `fd_logsoftmax_backward_graph(rows, width)` to get the emitted StableHLO as a string, including its final newline. Both dimensions must be between 1 and 1,048,576 inclusive. An out-of-range dimension returns an empty string. The streaming API `fd_logsoftmax_backward(rows, width)` remains available.

The [Blyx framework editor source](https://github.com/Rahulchaube1/blyxxxx/tree/framework-editors-2026.12/editors/frameworks) also documents the editor editions.

<!-- /blyx-installation-check -->

<!-- blyx-batch-api -->
## Compile several fixed shapes together

Import `vendor::fd_logsoftmax_backward::batch` and pass a Blyx argument list of shape strings to `fd_logsoftmax_backward_shape_bundle(shapes)`. For instance, `2x3`, `1x4`, `2x3` yields one StableHLO module with entries `@main_2x3` and `@main_1x4` in that order. Each entry has the same tensors and computation as the corresponding `fd_logsoftmax_backward_graph(rows, width)` module. Repeated shapes share an entry. A dimension must be a canonical decimal between 1 and 1,048,576. Empty lists and invalid shapes return an empty string.

From the extracted Nest package, run `blyxc native-run vendor/fd_logsoftmax_backward/batch_cli.blyx -- 2x3 1x4 2x3 > model.mlir`. A successful call writes the complete module. An invalid request exits with status 2 and writes its diagnostic to standard error.
