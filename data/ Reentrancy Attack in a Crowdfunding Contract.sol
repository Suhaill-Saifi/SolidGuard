// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract Crowdfunding {
    mapping(address => uint) public contributions;
    uint public goal = 100 ether;
    uint public raisedAmount;
    address public owner;

    constructor() {
        owner = msg.sender;
    }

    function contribute() public payable {
        contributions[msg.sender] += msg.value;
        raisedAmount += msg.value;
    }

    function withdraw() public {
        require(msg.sender == owner, "Not owner");
        require(raisedAmount >= goal, "Goal not reached");
        payable(owner).transfer(raisedAmount);
    }
}
