// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract Voting {
    mapping(address => bool) public hasVoted;
    address[] public voters;

    function vote() public {
        require(!hasVoted[msg.sender], "Already voted");
        hasVoted[msg.sender] = true;
        voters.push(msg.sender);
    }

    function getVoters() public view returns (address[] memory) {
        return voters;
    }
}
