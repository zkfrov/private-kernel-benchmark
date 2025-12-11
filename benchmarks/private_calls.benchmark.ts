import { type Wallet } from "@aztec/aztec.js/wallet";
import { type AztecLMDBStoreV2 } from "@aztec/kv-store/lmdb-v2";
import { AztecAddress } from "@aztec/aztec.js/addresses";

// Import types from benchmark package
import {
  Benchmark,
  type BenchmarkContext,
  type BenchmarkedInteraction,
} from "@defi-wonderland/aztec-benchmark";

import { PrivateCallsContract } from "../src/artifacts/PrivateCalls.js";
import { deployPrivateCalls, setupTestSuite } from "../src/ts/utils.js";

// Extend the BenchmarkContext from the new package
interface PrivateCallsBenchmarkContext extends BenchmarkContext {
  store: AztecLMDBStoreV2;
  wallet: Wallet;
  deployer: AztecAddress;
  accounts: AztecAddress[];
  privateCallsContract: PrivateCallsContract;
}

// Use export default class extending Benchmark
export default class PrivateCallsContractBenchmark extends Benchmark {
  /**
   * Sets up the benchmark environment for the PrivateCallsContract.
   * Creates PXE client, gets accounts, and deploys the contract.
   */
  async setup(): Promise<PrivateCallsBenchmarkContext> {
    const { store, wallet, accounts } = await setupTestSuite();
    const [deployer] = accounts;

    const deployedPrivateCallsContract = await deployPrivateCalls(
      wallet,
      deployer,
    );

    const privateCallsContract = await PrivateCallsContract.at(
      deployedPrivateCallsContract.address,
      wallet,
    );

    return { store, wallet, deployer, accounts, privateCallsContract };
  }

  /**
   * Returns the list of PrivateCallsContract methods to be benchmarked.
   */
  getMethods(context: PrivateCallsBenchmarkContext): BenchmarkedInteraction[] {
    const { wallet, accounts, privateCallsContract } = context;
    const [alice] = accounts;

    const methods = [
      {
        caller: alice,
        action: privateCallsContract
          .withWallet(wallet)
          .methods.empty_function(),
      },
      {
        caller: alice,
        action: privateCallsContract
          .withWallet(wallet)
          .methods.call_empty_function_1_time(),
      },
      {
        caller: alice,
        action: privateCallsContract
          .withWallet(wallet)
          .methods.call_empty_function_2_times(),
      },
      {
        caller: alice,
        action: privateCallsContract
          .withWallet(wallet)
          .methods.call_empty_function_3_times(),
      },
      {
        caller: alice,
        action: privateCallsContract
          .withWallet(wallet)
          .methods.call_empty_function_4_times(),
      },
      {
        caller: alice,
        action: privateCallsContract
          .withWallet(wallet)
          .methods.call_empty_function_5_times(),
      },
      {
        caller: alice,
        action: privateCallsContract
          .withWallet(wallet)
          .methods.call_empty_function_6_times(),
      },
      {
        caller: alice,
        action: privateCallsContract
          .withWallet(wallet)
          .methods.call_empty_function_7_times(),
      },
      {
        caller: alice,
        action: privateCallsContract
          .withWallet(wallet)
          .methods.call_empty_function_8_times(),
      },
    ] as BenchmarkedInteraction[];

    return methods.filter(Boolean);
  }

  async teardown(context: PrivateCallsBenchmarkContext): Promise<void> {
    await context.store.delete();
  }
}
