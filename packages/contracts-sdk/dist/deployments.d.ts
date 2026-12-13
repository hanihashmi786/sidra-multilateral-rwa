export interface Deployment {
    chainId: number;
    name: string;
    escrow: string;
    fee: string;
    rwa: string;
    treasury: string;
}
export declare const deployments: Record<"local" | "testnet" | "mainnet", Deployment>;
export type NetworkKey = keyof typeof deployments;
export declare function getDeployment(network: NetworkKey): Deployment;
