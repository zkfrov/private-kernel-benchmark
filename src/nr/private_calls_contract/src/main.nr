use aztec::macros::aztec;
pub mod test;

#[aztec]
pub contract PrivateCalls {
    // aztec library imports
    use aztec::macros::functions::external;

    /// @dev Does nothing
    #[external("private")]
    fn empty_function() {
        // do nothing
    }

    /// @dev Calls empty_function 1 time
    #[external("private")]
    fn call_empty_function_1_time() {
        PrivateCalls::at(context.this_address()).empty_function().call(&mut context);
    }

    /// @dev Calls empty_function 2 times
    #[external("private")]
    fn call_empty_function_2_times() {
        PrivateCalls::at(context.this_address()).empty_function().call(&mut context);
        PrivateCalls::at(context.this_address()).empty_function().call(&mut context);
    }

    /// @dev Calls empty_function 3 times
    #[external("private")]
    fn call_empty_function_3_times() {
        PrivateCalls::at(context.this_address()).empty_function().call(&mut context);
        PrivateCalls::at(context.this_address()).empty_function().call(&mut context);
        PrivateCalls::at(context.this_address()).empty_function().call(&mut context);
    }

    /// @dev Calls empty_function 4 times
    #[external("private")]
    fn call_empty_function_4_times() {
        PrivateCalls::at(context.this_address()).empty_function().call(&mut context);
        PrivateCalls::at(context.this_address()).empty_function().call(&mut context);
        PrivateCalls::at(context.this_address()).empty_function().call(&mut context);
        PrivateCalls::at(context.this_address()).empty_function().call(&mut context);
    }

    /// @dev Calls empty_function 5 times
    #[external("private")]
    fn call_empty_function_5_times() {
        PrivateCalls::at(context.this_address()).empty_function().call(&mut context);
        PrivateCalls::at(context.this_address()).empty_function().call(&mut context);
        PrivateCalls::at(context.this_address()).empty_function().call(&mut context);
        PrivateCalls::at(context.this_address()).empty_function().call(&mut context);
        PrivateCalls::at(context.this_address()).empty_function().call(&mut context);
    }

    /// @dev Calls empty_function 6 times
    #[external("private")]
    fn call_empty_function_6_times() {
        PrivateCalls::at(context.this_address()).empty_function().call(&mut context);
        PrivateCalls::at(context.this_address()).empty_function().call(&mut context);
        PrivateCalls::at(context.this_address()).empty_function().call(&mut context);
        PrivateCalls::at(context.this_address()).empty_function().call(&mut context);
        PrivateCalls::at(context.this_address()).empty_function().call(&mut context);
        PrivateCalls::at(context.this_address()).empty_function().call(&mut context);
    }

    /// @dev Calls empty_function 7 times
    #[external("private")]
    fn call_empty_function_7_times() {
        PrivateCalls::at(context.this_address()).empty_function().call(&mut context);
        PrivateCalls::at(context.this_address()).empty_function().call(&mut context);
        PrivateCalls::at(context.this_address()).empty_function().call(&mut context);
        PrivateCalls::at(context.this_address()).empty_function().call(&mut context);
        PrivateCalls::at(context.this_address()).empty_function().call(&mut context);
        PrivateCalls::at(context.this_address()).empty_function().call(&mut context);
        PrivateCalls::at(context.this_address()).empty_function().call(&mut context);
    }

    /// @dev Calls empty_function 8 times
    /// @notice MAX_PRIVATE_CALL_STACK_LENGTH_PER_CALL = 8;
    #[external("private")]
    fn call_empty_function_8_times() {
        PrivateCalls::at(context.this_address()).empty_function().call(&mut context);
        PrivateCalls::at(context.this_address()).empty_function().call(&mut context);
        PrivateCalls::at(context.this_address()).empty_function().call(&mut context);
        PrivateCalls::at(context.this_address()).empty_function().call(&mut context);
        PrivateCalls::at(context.this_address()).empty_function().call(&mut context);
        PrivateCalls::at(context.this_address()).empty_function().call(&mut context);
        PrivateCalls::at(context.this_address()).empty_function().call(&mut context);
        PrivateCalls::at(context.this_address()).empty_function().call(&mut context);
    }
}
