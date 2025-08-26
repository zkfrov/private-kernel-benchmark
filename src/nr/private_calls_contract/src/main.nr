use aztec::macros::aztec;
pub mod test;

#[aztec]
pub contract PrivateCalls {
    // aztec library imports
    use aztec::{
        macros::{functions::{initializer, private, public}, storage::storage},
        prelude::{AztecAddress, PublicImmutable},
    };
    

    // @param contract_address The address of the owner
    #[storage]
    struct Storage<Context> {
        contract_address: PublicImmutable<AztecAddress, Context>,
    }

    /// @dev Initialize the contract
    /// @param contract_address The address used to call
    #[public]
    #[initializer]
    fn constructor(contract_address: AztecAddress) {
        storage.contract_address.initialize(contract_address);
    }

    /// @dev Retrieves the address of the contract to call
    /// @return The address of the contract to call
    #[public]
    fn get_contract_address() -> AztecAddress {
        storage.contract_address.read()
    }

    /// @dev Does nothing
    #[private]
    fn empty_function() {
        // do nothing
    }

    /// @dev Calls empty_function 1 time
    #[private]
    fn call_empty_function_1_time() {
        PrivateCalls::at(storage.contract_address.read())
            .empty_function()
            .call(&mut context);
    }

    /// @dev Calls empty_function 2 times
    #[private]
    fn call_empty_function_2_times() {
        let contract_address = storage.contract_address.read();
        PrivateCalls::at(contract_address)
            .empty_function()
            .call(&mut context);
        PrivateCalls::at(contract_address)
            .empty_function()
            .call(&mut context);
    }

    /// @dev Calls empty_function 3 times
    #[private]
    fn call_empty_function_3_times() {
        let contract_address = storage.contract_address.read();
        PrivateCalls::at(contract_address)
            .empty_function()
            .call(&mut context);
        PrivateCalls::at(contract_address)
            .empty_function()
            .call(&mut context);
        PrivateCalls::at(contract_address)
            .empty_function()
            .call(&mut context);
    }

    /// @dev Calls empty_function 4 times
    #[private]
    fn call_empty_function_4_times() {
        let contract_address = storage.contract_address.read();
        PrivateCalls::at(contract_address)
            .empty_function()
            .call(&mut context);
        PrivateCalls::at(contract_address)
            .empty_function()
            .call(&mut context);
        PrivateCalls::at(contract_address)
            .empty_function()
            .call(&mut context);
        PrivateCalls::at(contract_address)
            .empty_function()
            .call(&mut context);
    }

    /// @notice MAX_PRIVATE_CALL_STACK_LENGTH_PER_CALL is 5
    /// @dev Calls empty_function 5 times
    #[private]
    fn call_empty_function_5_times() {
        let contract_address = storage.contract_address.read();
        PrivateCalls::at(contract_address)
            .empty_function()
            .call(&mut context);
        PrivateCalls::at(contract_address)
            .empty_function()
            .call(&mut context);
        PrivateCalls::at(contract_address)
            .empty_function()
            .call(&mut context);
        PrivateCalls::at(contract_address)
            .empty_function()
            .call(&mut context);
        PrivateCalls::at(contract_address)
            .empty_function()
            .call(&mut context);
    }
}