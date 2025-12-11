import { type PXE } from "@aztec/pxe/server";
import { createLogger } from "@aztec/aztec.js/log";
import { type Wallet } from "@aztec/aztec.js/wallet";
import { createStore } from "@aztec/kv-store/lmdb-v2";
import { AztecAddress } from "@aztec/aztec.js/addresses";
import { createPXE, getPXEConfig } from "@aztec/pxe/server";
import { type AztecLMDBStoreV2 } from "@aztec/kv-store/lmdb-v2";
import { Contract, type DeployOptions } from "@aztec/aztec.js/contracts";
import { createAztecNodeClient, waitForNode } from "@aztec/aztec.js/node";
import {
  registerInitialSandboxAccountsInWallet,
  TestWallet,
} from "@aztec/test-wallet/server";

import {
  PrivateCallsContract,
  PrivateCallsContractArtifact,
} from "../artifacts/PrivateCalls.js";

export const logger = createLogger("aztec:private-kernel-benchmark");

const { NODE_URL = "http://localhost:8080" } = process.env;
const node = createAztecNodeClient(NODE_URL);
await waitForNode(node);
const { PXE_VERSION = "2" } = process.env;
const pxeVersion = parseInt(PXE_VERSION);
const l1Contracts = await node.getL1ContractAddresses();
const config = getPXEConfig();
const fullConfig = { ...config, l1Contracts };
fullConfig.proverEnabled = false;

/**
 * Setup the PXE and the store
 * @param suffix - optional - The suffix to use for the store directory.
 * @returns The PXE and the store
 */
export const setupPXE = async (suffix?: string) => {
  const storeDir = suffix ? `store-${suffix}` : "store";
  const store: AztecLMDBStoreV2 = await createStore("pxe", pxeVersion, {
    dataDirectory: storeDir,
    dataStoreMapSizeKb: 1e6,
  });
  const pxe: PXE = await createPXE(node, fullConfig, { store });
  return { pxe, store };
};

/**
 * Setup the PXE, the store and the wallet
 * @param suffix - optional - The suffix to use for the store directory.
 * @returns The PXE, the store, the wallet and the accounts
 */
export const setupTestSuite = async (suffix?: string) => {
  const { pxe, store } = await setupPXE(suffix);
  const aztecNode = createAztecNodeClient(NODE_URL);
  const wallet: TestWallet = await TestWallet.create(aztecNode);
  const accounts: AztecAddress[] =
    await registerInitialSandboxAccountsInWallet(wallet);

  return {
    pxe,
    store,
    wallet,
    accounts,
  };
};

/**
 * Deploys the PrivateCalls contract.
 * @param deployer - The wallet to deploy the contract with.
 * @param owner - The address of the owner of the contract.
 * @returns A deployed contract instance.
 */
export async function deployPrivateCalls(
  wallet: Wallet,
  deployer: AztecAddress,
  options?: DeployOptions,
): Promise<PrivateCallsContract> {
  const contract = await Contract.deploy(
    wallet,
    PrivateCallsContractArtifact,
    [],
    undefined,
  )
    .send({ ...options, from: deployer })
    .deployed();
  return contract as PrivateCallsContract;
}
