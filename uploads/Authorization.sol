// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract Wallet {
    address public owner;

    constructor() {
        owner = msg.sender;
    }

    function execute(address to, uint amount) public {
        require(tx.origin == owner, "Not owner");
        payable(to).transfer(amount);
    }
}
