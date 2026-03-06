// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract RaceCondition {
    mapping(address => uint) public balances;

    function deposit() public payable {
        balances[msg.sender] += msg.value;
    }

    function withdraw(uint amount) public {
        if (balances[msg.sender] >= amount) {
            (bool success, ) = msg.sender.call{value: amount}("");
            require(success);
            balances[msg.sender] -= amount; // State updated after call
        }
    }
}
