// SPDX-License-Identifier: MIT
pragma solidity ^0.8.24;

/// @title ISmartRouter
/// @notice Minimal non-custodial multi-venue spot routing interface for EVM chains.
interface ISmartRouter {
    enum VenueType {
        UNISWAP_V3,
        UNISWAP_V4,
        SPOT_RFQ
    }

    struct RouteHop {
        VenueType venue;
        address target;
        address tokenIn;
        address tokenOut;
        bytes venueData;
    }

    struct ExactInputParams {
        address tokenIn;
        address tokenOut;
        uint256 amountIn;
        uint256 minAmountOut;
        address recipient;
        uint64 deadline;
        RouteHop[] hops;
    }

    event RouteExecuted(
        address indexed sender,
        address indexed tokenIn,
        address indexed tokenOut,
        uint256 amountIn,
        uint256 amountOut
    );

    error DeadlineExpired(uint64 deadline, uint256 currentTimestamp);
    error InsufficientOutput(uint256 received, uint256 minimum);

    function executeExactInput(ExactInputParams calldata params) external returns (uint256 amountOut);
}
