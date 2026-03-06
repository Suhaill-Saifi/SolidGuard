// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract Token {
    mapping(address => uint) public balances;

    function approve(address spender, uint amount) public {
        balances[spender] = amount;
    }
}
