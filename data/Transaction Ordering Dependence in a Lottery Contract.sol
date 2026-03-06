// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract Lottery {
    address[] public players;

    function enter() public payable {
        require(msg.value == 1 ether, "Entry fee is 1 ether");
        players.push(msg.sender);
    }

    function pickWinner() public {
        uint index = uint(keccak256(abi.encodePacked(block.difficulty, block.timestamp, players))) % players.length;
        payable(players[index]).transfer(address(this).balance);
    }
}
