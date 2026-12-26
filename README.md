# TD Bank Mobile Banking - AWS DevOps

A banking-sector DevOps project that deploys a containerized mobile-banking web application on AWS with infrastructure as code, automated CI/CD, load balancing, a managed database, and observability.

> Portfolio / learning project. Not affiliated with TD Bank; no real customer or banking data is used.

## Architecture
Users -> Application Load Balancer (ALB) -> Amazon ECS (Fargate) / EC2 Auto Scaling -> Amazon RDS (PostgreSQL, private subnets)
GitHub Actions -> Docker build -> Amazon ECR -> ECS service update
Amazon CloudWatch -> logs, metrics, alarms, dashboards
AWS Secrets Manager / SSM Parameter Store -> application secrets

## AWS services used
- Amazon ECS (Fargate): runs the containerized banking web app (EC2 launch type as alternative)
- Application Load Balancer: HTTPS entry point, health checks, target groups
- Amazon RDS for PostgreSQL: accounts/transactions data layer in private subnets
- Amazon ECR: private Docker image registry with scan on push
- Amazon CloudWatch: log groups, CPU/memory/5xx alarms, dashboard
- IAM: least-privilege task and GitHub OIDC deployment roles
- VPC: public subnets for ALB, private subnets for ECS tasks and RDS

## Repository structure
- app/ - Flask mobile-banking web app + health endpoint
- Dockerfile - container image, non-root user
- terraform/ - VPC, ALB, ECS, RDS, CloudWatch (main.tf, variables.tf)
- .github/workflows/deploy.yml - GitHub Actions CI/CD pipeline

## CI/CD pipeline (GitHub Actions)
1. On push / pull request: install dependencies, run tests and lint.
2. Build the Docker image.
3. Push the image to Amazon ECR tagged with the commit SHA.
4. Deploy to ECS by forcing a new deployment with the new image.
5. Smoke-test the ALB /health endpoint.

Authentication to AWS uses GitHub OIDC (aws-actions/configure-aws-credentials) - no long-lived AWS keys in GitHub.

## Run locally
docker build -t mobile-banking .
docker run -p 8080:8080 mobile-banking
curl http://localhost:8080/health

## Deploy with Terraform
cd terraform
terraform init
terraform plan
terraform apply

## Security and compliance notes
- TLS at the ALB, private subnets for the data tier, security groups scoped per tier
- Secrets in Secrets Manager, never committed to Git
- CloudWatch alarms on ALB 5xx, ECS CPU/memory, and RDS connections
- Image scanning in ECR and dependency checks in CI

## Author
Krishna Reddy - AWS DevOps portfolio project (banking sector).
