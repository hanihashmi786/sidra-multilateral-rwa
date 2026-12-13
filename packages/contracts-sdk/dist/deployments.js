// 各网络部署地址
// 真实地址由部署脚本 (scripts/deploy-hardhat.js / Deploy.s.sol) 写入 deployments/*.json，再同步到这里
// 目前为占位（零地址），tester 部署后替换即可
const ZERO = "0x0000000000000000000000000000000000000000";
export const deployments = {
    local: {
        chainId: 31337,
        name: "Hardhat / Anvil (local)",
        escrow: ZERO,
        fee: ZERO,
        rwa: ZERO,
        treasury: ZERO,
    },
    testnet: {
        chainId: 12345,
        name: "Sidra Testnet",
        escrow: ZERO,
        fee: ZERO,
        rwa: ZERO,
        treasury: ZERO,
    },
    mainnet: {
        chainId: 12346,
        name: "Sidra Mainnet",
        escrow: ZERO,
        fee: ZERO,
        rwa: ZERO,
        treasury: ZERO,
    },
};
export function getDeployment(network) {
    return deployments[network];
}
//# sourceMappingURL=deployments.js.map