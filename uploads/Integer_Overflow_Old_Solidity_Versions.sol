// SPDX-License-Identifier: MIT
pragma solidity ^0.4.24;

contract Overflow {
    uint8 public balance = 255;

    function add(uint8 _value) public {
        balance += _value; // Overflows here
    }
}
