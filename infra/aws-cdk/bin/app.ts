import * as cdk from "aws-cdk-lib";
import { NexusFlowStack } from "../lib/nexusflow-stack";

const app = new cdk.App();

new NexusFlowStack(app, "NexusFlowEnterpriseStack", {
  env: {
    account: process.env.CDK_DEFAULT_ACCOUNT,
    region: process.env.CDK_DEFAULT_REGION || "us-east-1",
  },
});
