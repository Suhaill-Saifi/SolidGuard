// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract Betting {
    uint public totalBets;
    mapping(address => uint) public bets;

    function placeBet() public payable {
        bets[msg.sender] += msg.value;
        totalBets += msg.value;
    }

    function refund() public {
        uint amount = bets[msg.sender];
        require(amount > 0, "No bet placed");
        bets[msg.sender] = 0;
        payable(msg.sender).transfer(amount);
    }
}
