import * as cdk from "aws-cdk-lib";
import { Construct } from "constructs";
import * as ec2 from "aws-cdk-lib/aws-ec2";
import * as ecs from "aws-cdk-lib/aws-ecs";
import * as rds from "aws-cdk-lib/aws-rds";
import * as sqs from "aws-cdk-lib/aws-sqs";
import * as logs from "aws-cdk-lib/aws-logs";

export class NexusFlowStack extends cdk.Stack {
  constructor(scope: Construct, id: string, props?: cdk.StackProps) {
    super(scope, id, props);

    const vpc = new ec2.Vpc(this, "NexusFlowVpc", {
      maxAzs: 2,
      natGateways: 1,
    });

    const cluster = new ecs.Cluster(this, "NexusFlowCluster", {
      vpc,
      containerInsights: true,
    });

    new sqs.Queue(this, "WorkflowEventsQueue", {
      visibilityTimeout: cdk.Duration.seconds(60),
      retentionPeriod: cdk.Duration.days(4),
    });

    new rds.DatabaseInstance(this, "NexusFlowPostgres", {
      engine: rds.DatabaseInstanceEngine.postgres({
        version: rds.PostgresEngineVersion.VER_16_3,
      }),
      instanceType: ec2.InstanceType.of(ec2.InstanceClass.T4G, ec2.InstanceSize.MICRO),
      vpc,
      allocatedStorage: 20,
      maxAllocatedStorage: 100,
      deletionProtection: true,
    });

    new logs.LogGroup(this, "NexusFlowServiceLogs", {
      retention: logs.RetentionDays.ONE_MONTH,
    });

    new cdk.CfnOutput(this, "ClusterName", { value: cluster.clusterName });
  }
}
