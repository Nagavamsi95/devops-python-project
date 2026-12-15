# AWS DevOps Project Architecture

```mermaid
flowchart TD
    A[Developer] --> B[GitHub Repository]
    B --> C[GitHub Actions CI/CD]

    C --> D[Pytest Automated Tests]
    D --> E[Build Docker Image]

    E --> F[GitHub OIDC Authentication]
    F --> G[AWS IAM Role]
    G --> H[Amazon ECR]

    H --> I[Trivy Vulnerability Scan]
    I --> J{Security Scan Passed?}

    J -->|Yes| K[AWS Systems Manager]
    J -->|No| X[Pipeline Failed]

    K --> L[EC2 Ubuntu Server]
    L --> M[Docker Container]
    M --> N[Flask Application with Gunicorn]

    N --> O[Users via HTTP Port 80]

    M --> P[CloudWatch Logs]
    L --> Q[CloudWatch Metrics]
```

## Architecture Overview

1. Developer pushes code to GitHub.
2. GitHub Actions runs automated tests.
3. Docker builds the application image.
4. GitHub OIDC authenticates with AWS IAM.
5. The Docker image is pushed to Amazon ECR.
6. Trivy scans the image for OS and Python library vulnerabilities.
7. Deployment proceeds only when the security scan passes.
8. AWS Systems Manager deploys the image to EC2.
9. Docker runs the Flask application using Gunicorn.
10. CloudWatch collects application logs and server metrics.

## Security Features

- GitHub OIDC authentication.
- Least-privilege AWS IAM permissions.
- Trivy vulnerability scanning.
- Docker non-root user.
- AWS Systems Manager instead of SSH.
- CloudWatch logging and monitoring.
