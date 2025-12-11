# Aztec Private Kernel Benchmark

<div align="center"><strong>Measuring the cost of private function calls in Aztec</strong></div>
<div align="center">Benchmark suite for analyzing gate count overhead in Aztec's private kernel circuits</div>

<br />

## Overview

This repository benchmarks the gate count overhead introduced by nested private function calls in Aztec. It measures how the total gate count scales as you increase the number of private-to-private calls within a transaction.

### Key Findings

Each additional private function call adds approximately **~104,825 gates** to the transaction:
- `private_kernel_inner`: ~99,327 gates
- Contract function execution: ~5,497 gates

The baseline overhead for a single private function (no nested calls) is **~385,283 gates**, which includes:
- `SchnorrAccount:entrypoint`: ~23,744 gates
- `private_kernel_init`: ~46,760 gates
- `private_kernel_inner`: ~99,327 gates
- `private_kernel_reset`: ~116,730 gates
- `private_kernel_tail`: ~54,146 gates
- `hiding_kernel`: ~39,079 gates

> **Note:** The maximum number of nested private calls per function is 8, as defined by `MAX_PRIVATE_CALL_STACK_LENGTH_PER_CALL`.

## Results

![Gate Count Breakdown](plots/gate_count_breakdown.png)

### Summary Table

| Function | Total Gates |
|----------|-------------|
| `empty_function` (baseline) | 385,283 |
| `call_empty_function_1_time` | 490,108 |
| `call_empty_function_2_times` | 594,932 |
| `call_empty_function_3_times` | 699,757 |
| `call_empty_function_4_times` | 804,581 |
| `call_empty_function_5_times` | 909,406 |
| `call_empty_function_6_times` | 1,014,230 |
| `call_empty_function_7_times` | 1,119,055 |
| `call_empty_function_8_times` | 1,223,879 |

## Setup

### Prerequisites

1. **Node.js** >= 22.0.0
2. **Yarn** >= 1.22.0
3. **Docker** installed and running (required for Aztec sandbox)
4. **Aztec CLI** - Install by following [Aztec documentation](https://docs.aztec.network/developers/getting_started)

### Installation

```bash
yarn install
```

## Build

Compile the Noir contracts and generate TypeScript artifacts:

```bash
yarn build
```

Or use the shorthand:

```bash
yarn ccc  # clean, compile, codegen
```

## Running Benchmarks

Benchmarks require the Aztec sandbox. You have two options:

### Option 1: Automatic Sandbox Management (Recommended)

```bash
yarn bench
```

The sandbox will start automatically and stop when benchmarks complete.

### Option 2: Manual Sandbox Control

```bash
# Terminal 1: Start sandbox manually
aztec start --sandbox

# Terminal 2: Run benchmarks
yarn bench
```

Benchmark results are saved to `benchmarks/private_calls.benchmark.json`.

## Generating Plots

After running benchmarks, generate visualizations:

```bash
# Static PNG plots
yarn plot:non-interactive

# Interactive HTML plots
yarn plot:interactive
```

Generated plots are saved to the `plots/` directory.

## Running Tests

### All Tests

```bash
yarn test
```

### Noir Contract Tests Only

```bash
yarn test:nr
```

### TypeScript Integration Tests Only

```bash
yarn test:js
```

## Project Structure

```
├── src/
│   ├── nr/                        # Noir contracts
│   │   └── private_calls_contract/
│   │       └── src/main.nr        # Benchmark contract with nested calls
│   ├── ts/                        # TypeScript tests and utilities
│   └── artifacts/                 # Generated TypeScript bindings
├── benchmarks/                    # Benchmark definitions and results
│   ├── private_calls.benchmark.ts
│   └── private_calls.benchmark.json
├── plots/                         # Generated visualizations
├── scripts/                       # Plotting scripts
└── target/                        # Compiled Noir artifacts
```

## How It Works

The benchmark contract (`PrivateCalls`) contains functions that perform varying numbers of nested private calls:

```noir
#[external("private")]
fn empty_function() {
    // Baseline: no nested calls
}

#[external("private")]
fn call_empty_function_1_time() {
    PrivateCalls::at(context.this_address()).empty_function().call(&mut context);
}

#[external("private")]
fn call_empty_function_2_times() {
    PrivateCalls::at(context.this_address()).empty_function().call(&mut context);
    PrivateCalls::at(context.this_address()).empty_function().call(&mut context);
}

// ... up to 8 nested calls
```

Each function is benchmarked to measure the total gate count, providing insights into the overhead of Aztec's private kernel circuits.

## Available Scripts

| Command | Description |
|---------|-------------|
| `yarn build` | Compile contracts and generate TypeScript bindings |
| `yarn ccc` | Clean, compile, and codegen (shorthand) |
| `yarn test` | Run all tests (Noir + TypeScript) |
| `yarn test:nr` | Run Noir contract tests only |
| `yarn test:js` | Run TypeScript integration tests only |
| `yarn bench` | Run benchmarks |
| `yarn plot:non-interactive` | Generate static PNG plots |
| `yarn plot:interactive` | Generate interactive HTML plots |
| `yarn lint:prettier` | Format code with Prettier |
| `yarn clean` | Remove build artifacts |

## Aztec Version

This benchmark is built for **Aztec 3.0.0-devnet.2**.

## Resources

- [Aztec Documentation](https://docs.aztec.network/)
- [Noir Language Documentation](https://noir-lang.org/)
- [Aztec Private Kernel Circuits](https://docs.aztec.network/aztec/concepts/circuits/kernels/private_kernel)

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
