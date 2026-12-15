# AWS DevOps Project Architecture

```mermaid
flowchart TD
    A[Developer] --> B[GitHub Repository]
    B --> C[GitHub Actions CI/CD]
    C --> D[Pytest Tests]
    D --> E[Build Docker Image]
    E --> F[GitHub OIDC]
    F --> G[AWS IAM Role]
    G --> H[Amazon ECR]
    C --> I[AWS Systems Manager]
    I --> J[EC2 Ubuntu Server]
    H --> J
    J --> K[Docker Container]
    K --> L[Flask Application with Gunicorn]
    L --> M[Users via HTTP Port 80]
    K --> N[CloudWatch Logs]
    J --> O[CloudWatch Metrics]
```

## Architecture Overview

1. Developer pushes code to GitHub.
2. GitHub Actions runs automated tests.
3. Docker builds the application image.
4. GitHub OIDC authenticates with AWS IAM.
5. The image is pushed to Amazon ECR.
6. AWS Systems Manager deploys it to EC2.
7. Docker runs the Flask application.
8. CloudWatch monitors logs and metrics.
