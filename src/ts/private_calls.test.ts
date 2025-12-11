import { TxStatus } from "@aztec/aztec.js/tx";
import { TestWallet } from "@aztec/test-wallet/server";
import { AztecAddress } from "@aztec/aztec.js/addresses";
import { type AztecLMDBStoreV2 } from "@aztec/kv-store/lmdb-v2";

import { PrivateCallsContract } from "../artifacts/PrivateCalls.js";

import { deployPrivateCalls, setupTestSuite } from "./utils.js";

import { describe, it, expect, beforeAll, beforeEach, afterAll } from "vitest";

describe("PrivateCalls Contract", () => {
  let store: AztecLMDBStoreV2;

  let wallet: TestWallet;
  let accounts: AztecAddress[];

  let alice: AztecAddress;
  let bob: AztecAddress;
  let carl: AztecAddress;

  let privateCallsContract: PrivateCallsContract;

  beforeAll(async () => {
    ({ store, wallet, accounts } = await setupTestSuite());

    [alice, bob, carl] = accounts;
  });

  beforeEach(async () => {
    privateCallsContract = await deployPrivateCalls(wallet, alice);
  });

  afterAll(async () => {
    await store.delete();
  });

  it("call_empty_function", async () => {
    const tx = await privateCallsContract
      .withWallet(wallet)
      .methods.empty_function()
      .send({ from: alice })
      .wait();
    expect(tx.status).toEqual(TxStatus.SUCCESS);
  });

  it("call_empty_function_1_time", async () => {
    const tx = await privateCallsContract
      .withWallet(wallet)
      .methods.call_empty_function_1_time()
      .send({ from: alice })
      .wait();
    expect(tx.status).toEqual(TxStatus.SUCCESS);
  });

  it("call_empty_function_2_times", async () => {
    const tx = await privateCallsContract
      .withWallet(wallet)
      .methods.call_empty_function_2_times()
      .send({ from: alice })
      .wait();
    expect(tx.status).toEqual(TxStatus.SUCCESS);
  });

  it("call_empty_function_3_times", async () => {
    const tx = await privateCallsContract
      .withWallet(wallet)
      .methods.call_empty_function_3_times()
      .send({ from: alice })
      .wait();
    expect(tx.status).toEqual(TxStatus.SUCCESS);
  });

  it("call_empty_function_4_times", async () => {
    const tx = await privateCallsContract
      .withWallet(wallet)
      .methods.call_empty_function_4_times()
      .send({ from: alice })
      .wait();
    expect(tx.status).toEqual(TxStatus.SUCCESS);
  });

  it("call_empty_function_5_times", async () => {
    const tx = await privateCallsContract
      .withWallet(wallet)
      .methods.call_empty_function_5_times()
      .send({ from: alice })
      .wait();
    expect(tx.status).toEqual(TxStatus.SUCCESS);
  });

  it("call_empty_function_6_times", async () => {
    const tx = await privateCallsContract
      .withWallet(wallet)
      .methods.call_empty_function_6_times()
      .send({ from: alice })
      .wait();
    expect(tx.status).toEqual(TxStatus.SUCCESS);
  });

  it("call_empty_function_7_times", async () => {
    const tx = await privateCallsContract
      .withWallet(wallet)
      .methods.call_empty_function_7_times()
      .send({ from: alice })
      .wait();
    expect(tx.status).toEqual(TxStatus.SUCCESS);
  });

  it("call_empty_function_8_times", async () => {
    const tx = await privateCallsContract
      .withWallet(wallet)
      .methods.call_empty_function_8_times()
      .send({ from: alice })
      .wait();
    expect(tx.status).toEqual(TxStatus.SUCCESS);
  });
});
