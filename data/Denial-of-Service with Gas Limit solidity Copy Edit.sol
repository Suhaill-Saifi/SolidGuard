// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract DoS {
    address[] public users;

    function register() public {
        users.push(msg.sender);
    }

    function rewardAll() public {
        for (uint i = 0; i < users.length; i++) {
            payable(users[i]).transfer(1 ether); // Can run out of gas
        }
    }

    receive() external payable {}
}
