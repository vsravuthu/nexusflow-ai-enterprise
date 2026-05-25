# AWS Deployment Design

## Target AWS Architecture

```mermaid
flowchart TD
    Client[Web Client] --> ALB[Application Load Balancer]
    ALB --> ECS[ECS Fargate API Service]
    ECS --> RDS[(RDS PostgreSQL)]
    ECS --> SQS[SQS Workflow Queue]
    SQS --> Worker[ECS Fargate Worker]
    ECS --> CW[CloudWatch Logs and Metrics]
    Worker --> CW
    ECS --> SM[Secrets Manager]
```

## Recommended AWS Services

- ECS Fargate for API and worker services
- RDS PostgreSQL for transactional data
- SQS for workflow events
- EventBridge for cross-system event routing
- CloudWatch for logs, metrics, and alarms
- Secrets Manager for secrets
- VPC with private subnets for database isolation
- AWS CDK for infrastructure as code

## Deployment Maturity Levels

### Level 1: Local
- Python API
- Streamlit dashboard
- Docker Compose
- Local tests

### Level 2: Cloud MVP
- ECS Fargate API
- RDS PostgreSQL
- SQS queue
- CloudWatch logs

### Level 3: Production-Ready
- Multi-AZ database
- Autoscaling
- WAF
- CI/CD deployment
- OpenTelemetry collector
- Alarm policy
- Backup and restore runbook
