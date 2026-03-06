// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract KingOfEther {
    address public king;
    uint public highestBid;

    constructor() {
        king = msg.sender;
        highestBid = 1 ether;
    }

    function claimThrone() public payable {
        require(msg.value > highestBid, "Bid too low");

        // Vulnerability: if the king is a contract with a fallback that reverts, this will fail
        (bool sent, ) = king.call{value: highestBid}("");
        require(sent, "Failed to send Ether");

        king = msg.sender;
        highestBid = msg.value;
    }

    function getKing() public view returns (address) {
        return king;
    }
}
