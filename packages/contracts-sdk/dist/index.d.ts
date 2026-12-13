export * from "./abi";
export * from "./deployments";
export declare const SERVICES: readonly [{
    readonly id: 0;
    readonly key: "InspectionOnChain";
    readonly label: "检测上链";
    readonly feeEth: "0.001";
}, {
    readonly id: 1;
    readonly key: "BatchMint";
    readonly label: "批次凭证铸造";
    readonly feeEth: "0.001";
}, {
    readonly id: 2;
    readonly key: "PriorityListing";
    readonly label: "优先展示";
    readonly feeEth: "0.002";
}, {
    readonly id: 3;
    readonly key: "DisputeArbitration";
    readonly label: "纠纷仲裁";
    readonly feeEth: "0.003";
}, {
    readonly id: 4;
    readonly key: "SettlementChannel";
    readonly label: "结算通道技术服务";
    readonly feeEth: "0.001";
}];
export type ServiceItem = (typeof SERVICES)[number];
export declare const ServiceEnum: {
    readonly InspectionOnChain: 0;
    readonly BatchMint: 1;
    readonly PriorityListing: 2;
    readonly DisputeArbitration: 3;
    readonly SettlementChannel: 4;
};
export type ServiceId = (typeof ServiceEnum)[keyof typeof ServiceEnum];
