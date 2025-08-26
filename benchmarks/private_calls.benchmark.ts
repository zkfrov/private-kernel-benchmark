import { type AccountWallet, type PXE, createPXEClient, AztecAddress } from "@aztec/aztec.js";
import { getInitialTestAccountsWallets } from "@aztec/accounts/testing";

// Import types from benchmark package
import {
  Benchmark,
  type BenchmarkContext,
  type BenchmarkedInteraction,
} from "@defi-wonderland/aztec-benchmark";

import { PrivateCallsContract } from "../src/artifacts/PrivateCalls.js";
import { deployPrivateCalls } from "../src/ts/utils.js";

// Extend the BenchmarkContext from the new package
interface PrivateCallsBenchmarkContext extends BenchmarkContext {
  pxe: PXE;
  deployer: AccountWallet;
  accounts: AccountWallet[];
  privateCallsCaller: PrivateCallsContract;
}

// Use export default class extending Benchmark
export default class PrivateCallsContractBenchmark extends Benchmark {
  /**
   * Sets up the benchmark environment for the PrivateCallsContract.
   * Creates PXE client, gets accounts, and deploys the contract.
   */
  async setup(): Promise<PrivateCallsBenchmarkContext> {
    const { BASE_PXE_URL = "http://localhost" } = process.env;
    const pxe = createPXEClient(`${BASE_PXE_URL}:8080`);
    const accounts = await getInitialTestAccountsWallets(pxe);
    const deployer = accounts[0]!;
    const deployedPrivateCallsContract = await deployPrivateCalls(
      deployer,
      deployer.getAddress(),
    );
    const privateCallsContract = await PrivateCallsContract.at(
      deployedPrivateCallsContract.address,
      deployer,
    );
    const calleeAddress = privateCallsContract.address;

    const privateCallsCaller = await deployPrivateCalls(
      deployer,
      calleeAddress,
    );
    return { pxe, deployer, accounts, privateCallsCaller };
  }

  /**
   * Returns the list of PrivateCallsContract methods to be benchmarked.
   */
  getMethods(context: PrivateCallsBenchmarkContext): BenchmarkedInteraction[] {
    const { privateCallsCaller, accounts } = context;
    const [alice] = accounts;

    const methods = [
      privateCallsCaller.withWallet(alice).methods.empty_function(),
      privateCallsCaller.withWallet(alice).methods.call_empty_function_1_time(),
      privateCallsCaller.withWallet(alice).methods.call_empty_function_2_times(),
      privateCallsCaller.withWallet(alice).methods.call_empty_function_3_times(),
      privateCallsCaller.withWallet(alice).methods.call_empty_function_4_times(),
      privateCallsCaller.withWallet(alice).methods.call_empty_function_5_times(),
    ] as BenchmarkedInteraction[];

    return methods.filter(Boolean);
  }
}
