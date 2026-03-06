// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract Logic {
    uint public num;

    function setNum(uint _num) public {
        num = _num;
    }
}

contract DelegateCallVuln {
    address public logicContract;

    constructor(address _logic) {
        logicContract = _logic;
    }

    function set(uint _num) public {
        logicContract.delegatecall(abi.encodeWithSignature("setNum(uint256)", _num));
    }
}
