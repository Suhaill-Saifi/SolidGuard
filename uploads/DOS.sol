// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract DOS {
    mapping(address => uint256) public balances;
    address[] public users;

    function deposit() external payable {
        balances[msg.sender] += msg.value;
        users.push(msg.sender);
    }

    function withdrawAll() external {
        require(msg.sender == tx.origin, "Contracts not allowed");

        for (uint256 i = 0; i < users.length; i++) {
            payable(users[i]).transfer(balances[users[i]]);
            balances[users[i]] = 0;
        }
    }
}
