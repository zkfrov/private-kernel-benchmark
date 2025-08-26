import {
  PrivateCallsContract,
} from "../artifacts/PrivateCalls.js";
import {
  AccountWallet,
  CompleteAddress,
  PXE,
  AccountWalletWithSecretKey,
} from "@aztec/aztec.js";
import { getInitialTestAccountsWallets } from "@aztec/accounts/testing";
import { deployPrivateCalls, setupSandbox } from "./utils.js";
import { describe, it, expect, beforeAll, beforeEach } from "vitest";

describe("PrivateCalls Contract", () => {
  let pxe: PXE;
  let wallets: AccountWalletWithSecretKey[] = [];
  let accounts: CompleteAddress[] = [];

  let alice: AccountWallet;
  let bob: AccountWallet;
  let carl: AccountWallet;

  let privateCallsCallee: PrivateCallsContract;
  let privateCallsCaller: PrivateCallsContract;

  beforeAll(async () => {
    pxe = await setupSandbox();

    wallets = await getInitialTestAccountsWallets(pxe);
    accounts = wallets.map((w) => w.getCompleteAddress());

    alice = wallets[0];
    bob = wallets[1];
    carl = wallets[2];
  });

  beforeEach(async () => {
    privateCallsCallee = await deployPrivateCalls(alice, alice.getAddress());
    privateCallsCaller = await deployPrivateCalls(alice, privateCallsCallee.address);
  });

  it("call_empty_function", async () => {
    await privateCallsCaller.methods.empty_function().send().wait();
  });

  it("call_empty_function_1_time", async () => {
    await privateCallsCaller.methods.call_empty_function_1_time().send().wait();
  });

  it("call_empty_function_2_times", async () => {
    await privateCallsCaller.methods.call_empty_function_2_times().send().wait();
  });

  it("call_empty_function_3_times", async () => {
    await privateCallsCaller.methods.call_empty_function_3_times().send().wait();
  });

  it("call_empty_function_4_times", async () => {
    await privateCallsCaller.methods.call_empty_function_4_times().send().wait();
  });

  it("call_empty_function_5_times", async () => {
    await privateCallsCaller.methods.call_empty_function_5_times().send().wait();
  });
});
