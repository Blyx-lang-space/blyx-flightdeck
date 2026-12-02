# adamw-step

![Bohemian waxwing](assets/logo.png)

Apply AdamW with decoupled decay, beta1=0.9 and beta2=0.999. Pass bias denominators 1-beta^step and nonnegative second moments.

Inputs in order: weight, grad, moment, variance, lr, decay, correction1, correction2. Outputs in order: updated, m, v.

Import this module into a Blyx program and call fd_adamw_step(rows, width) to emit a StableHLO module on standard output. Supply positive fixed dimensions within the documented Flightdeck shape limits.

<!-- blyx-installation-check -->
## Check the installation

After extracting the Nest archive, run this command from the directory containing `vendor/`. The check uses the Blyx 0.2.3 general native toolchain.

```sh
blyxc native-run vendor/fd_adamw_step/verify_install.blyx
```

On success it prints `fd_adamw_step: installation checks passed` and exits with status 0. A failure prints its check number and description on standard error and exits with status 1. The cases exercise the graph signature, an operation, result tensors and shape errors.

To call the 7 checks from your own Blyx test program, import `vendor::fd_adamw_step::verification` and call `fd_adamw_step_verify_install()`. The function returns zero on success or the first failed check number. Pass the number to `fd_adamw_step_check_name(code)` to retrieve the description.

Call `fd_adamw_step_graph(rows, width)` to get the emitted StableHLO as a string, including its final newline. Both dimensions must be between 1 and 1,048,576 inclusive. An out-of-range dimension returns an empty string. The streaming API `fd_adamw_step(rows, width)` remains available.

The [Blyx framework editor source](https://github.com/Rahulchaube1/blyxxxx/tree/framework-editors-2026.12/editors/frameworks) also documents the editor editions.

<!-- /blyx-installation-check -->
