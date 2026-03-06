// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract Token {
    mapping(address => uint) public balances;
    address public owner;

    constructor() {
        owner = msg.sender;
    }

    function mint(address to, uint amount) public {
        require(msg.sender == owner, "Not owner");
        balances[to] += amount;
    }

    function selfDestruct() public {
        require(msg.sender == owner, "Not owner");
        selfdestruct(payable(owner));
    }
}
