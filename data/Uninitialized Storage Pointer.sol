// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract StoragePointer {
    struct Data {
        uint value;
    }

    Data[] public records;

    function add() public {
        Data memory temp;
        temp.value = 123;
        records.push(temp); // Memory struct used instead of storage
    }
}
