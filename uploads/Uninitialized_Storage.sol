// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract DataStorage {
    struct Data {
        uint value;
    }

    Data[] public data;

    function store(uint _value) public {
        Data memory newData;
        newData.value = _value;
        data.push(newData);
    }
}
