// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract NoInputValidation {
    mapping(address => uint) public balances;

    function setBalance(address user, uint amount) public {
        balances[user] = amount; // No checks on sender permissions
    }
}
