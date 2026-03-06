// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract TxOrigin {
    address owner;

    constructor() {
        owner = msg.sender;
    }

    function transfer() public {
        require(tx.origin == owner); // Unsafe auth
        payable(msg.sender).transfer(1 ether);
    }

    receive() external payable {}
}
