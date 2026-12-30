# AWS IAM Security and Least-Privilege Access Management

A collection of AWS Identity and Access Management (IAM) security configurations demonstrating least-privilege access, IAM role trust relationships, cross-account access, permissions boundaries, and workload-specific permissions.

This repository focuses on practical IAM security scenarios commonly encountered in AWS infrastructure and DevOps environments.

## Project Overview

Managing IAM permissions is an important part of securing AWS infrastructure.

Overly permissive policies, unrestricted role assumptions, and long-term credentials can introduce unnecessary security risks.

This project demonstrates how IAM policies and trust relationships can be organized to support secure access management across AWS services and accounts.

### Security Principles

- Principle of least privilege
- Role-based access management
- Temporary credentials through IAM roles
- Restricted cross-account access
- Service-specific permissions
- IAM permissions boundaries
- Resource-level permission scoping
- Separation of trust and permissions policies
- Policy syntax validation

## Architecture

The repository demonstrates three primary IAM access patterns.

### 1. AWS Service Role Access

```text
EC2 / Lambda / ECS
        |
        v
IAM Role Trust Policy
        |
        v
IAM Execution / Task Role
        |
        v
IAM Permissions Policy
        |
        v
Authorized AWS Resources
```

AWS services assume IAM roles and receive temporary credentials to perform authorized operations.

### 2. Cross-Account Access

```text
AWS Account A (DevOps)
Account ID: 111111111111
        |
        | sts:AssumeRole
        v
AWS Account B (Production)
Account ID: 222222222222
        |
        v
ProductionReadOnlyRole
        |
        v
EC2 and CloudWatch
Read-Only Operations
```

The source role requires permission to assume the target role.

The target role must trust the source principal and have appropriate resource permissions.

Both account IDs are placeholders.

### 3. IAM Permissions Boundaries

```text
Identity-Based Policy
         +
Permissions Boundary
         |
         v
Maximum Effective Permissions
```

A permissions boundary limits permissions available through identity-based policies.

Effective access also depends on applicable resource-based policies, service control policies, explicit denies, and other AWS IAM evaluation rules.

## Repository Structure

```text
aws-iam-security/
|
|-- iam-policies/
|   |-- s3-readonly-policy.json
|   |-- ec2-readonly-policy.json
|   |-- cloudwatch-logs-policy.json
|
|-- iam-roles/
|   |-- ec2-trust-policy.json
|   |-- lambda-trust-policy.json
|   |-- ecs-task-trust-policy.json
|
|-- cross-account-access/
|   |-- cross-account-trust-policy.json
|   |-- assume-role-policy.json
|   |-- production-readonly-policy.json
|
|-- permission-boundaries/
|   |-- devops-permissions-boundary.json
|   |-- application-permissions-boundary.json
|
|-- service-roles/
|   |-- ec2-application-policy.json
|   |-- lambda-execution-policy.json
|   |-- ecs-task-policy.json
|
|-- scripts/
|   |-- validate-policies.py
|
|-- README.md
```

## 1. Least-Privilege IAM Policies

**Directory:** `iam-policies/`

Contains example IAM permissions policies for common operational requirements.

### S3 Read-Only Access

**File:** `s3-readonly-policy.json`

Provides:

- Permission to list a specific S3 bucket
- Permission to read objects from that bucket
- No object upload or deletion permissions
- Resource-specific access restrictions

Example bucket:

`example-application-data`

### EC2 Infrastructure Inspection

**File:** `ec2-readonly-policy.json`

Provides read-only permissions for inspecting:

- EC2 instances
- Instance status
- EBS volumes and snapshots
- Security groups
- VPCs and subnets
- Route tables
- Network interfaces
- Availability Zones

The policy does not grant instance creation, termination, or modification permissions.

### CloudWatch Logs Access

**File:** `cloudwatch-logs-policy.json`

Allows applications to:

- Create log streams
- Publish log events

Permissions are restricted to log streams within the example `/application/backend` log group.

The log group must already exist.

## 2. IAM Role Trust Policies

**Directory:** `iam-roles/`

IAM trust policies define which principals are allowed to assume an IAM role.

### EC2 Trust Policy

**File:** `ec2-trust-policy.json`

Allows the EC2 service principal to assume a role.

An EC2 instance profile is required when associating the role with an EC2 instance.

### Lambda Trust Policy

**File:** `lambda-trust-policy.json`

Allows the Lambda service principal to assume an execution role.

### ECS Task Trust Policy

**File:** `ecs-task-trust-policy.json`

Allows ECS tasks to assume an IAM task role.

The trust policy includes:

- AWS account restriction
- Source ARN condition
- ECS service principal

These conditions help reduce confused deputy risks.

Trust policies define who can assume a role. They do not grant application permissions by themselves.

## 3. Cross-Account IAM Access

**Directory:** `cross-account-access/`

Demonstrates restricted IAM role assumption between AWS accounts.

### Example Scenario

A DevOps role in Account A requires operational read-only access to selected resources in Account B.

| Component | Example |
|-----------|---------|
| Source account | 111111111111 |
| Target account | 222222222222 |
| Source role | DevOpsReadOnlyRole |
| Target role | ProductionReadOnlyRole |

### Cross-Account Trust Policy

**File:** `cross-account-trust-policy.json`

Configures the target role to trust a specific source IAM role.

The example includes an MFA condition.

MFA requirements must be evaluated against the authentication method and session context used to assume the role.

### AssumeRole Permissions

**File:** `assume-role-policy.json`

Allows the source role to call `sts:AssumeRole` for the specified target role.

### Production Read-Only Permissions

**File:** `production-readonly-policy.json`

Defines selected read-only permissions for:

- EC2 infrastructure inspection
- CloudWatch metrics
- CloudWatch alarms

This example does not provide unrestricted read-only access to the entire AWS account.

## 4. IAM Permissions Boundaries

**Directory:** `permission-boundaries/`

Permissions boundaries define the maximum permissions an IAM user or role can receive through identity-based policies.

They do not grant permissions independently.

### DevOps Permissions Boundary

**File:** `devops-permissions-boundary.json`

Defines a boundary allowing selected:

- EC2 read-only operations
- CloudWatch monitoring operations
- S3 bucket listing

### Application Permissions Boundary

**File:** `application-permissions-boundary.json`

Restricts maximum identity-based permissions to:

- S3 bucket listing
- S3 object reading
- CloudWatch Logs publishing

These examples demonstrate how permission boundaries can support IAM governance.

Actual effective permissions depend on the complete IAM policy evaluation context.

## 5. AWS Workload Service Roles

**Directory:** `service-roles/`

Contains example permissions policies for AWS application workloads.

### EC2 Application Policy

**File:** `ec2-application-policy.json`

Provides:

- S3 read-only access
- CloudWatch Logs publishing permissions

Can be paired with the EC2 trust policy.

### Lambda Execution Policy

**File:** `lambda-execution-policy.json`

Allows a Lambda function to:

- Create CloudWatch log streams
- Publish log events

The example assumes the Lambda log group already exists.

### ECS Task Policy

**File:** `ecs-task-policy.json`

Provides application-level permissions for:

- S3 object reading
- S3 bucket listing
- CloudWatch Logs publishing

For ECS workloads using the `awslogs` log driver, logging permissions are generally associated with the ECS task execution role.

This example focuses on application permissions through the task role.

## 6. IAM Policy Validation

**Directory:** `scripts/`

### JSON Validation Script

**File:** `validate-policies.py`

The Python script automatically discovers JSON files in the repository and validates their syntax.

It uses Python's standard library and does not require AWS credentials.

### Run Validation

From the repository root:

```bash
python3 scripts/validate-policies.py
```

### Validation Results

The repository's 14 JSON policy files were checked using the validation script.

```text
Validated 14 JSON files.
Passed: 14
Failed: 0
```

### Validation Scope

The script checks:

- JSON syntax
- File readability
- JSON parsing errors

It does not validate:

- IAM action compatibility
- Resource-level permission support
- Trust policy semantics
- IAM policy security effectiveness
- Actual AWS permissions

Additional IAM-specific validation is recommended before production use.

## 7. Security Considerations

Before implementing these examples in an AWS environment:

1. Replace example account IDs and resource names.
2. Review each policy against actual workload requirements.
3. Avoid unnecessary wildcard permissions.
4. Restrict IAM role trust relationships.
5. Review cross-account access requirements.
6. Validate permissions boundaries against intended access.
7. Review applicable resource-based policies and explicit denies.
8. Use temporary credentials instead of long-term access keys where possible.
9. Validate IAM policies using AWS IAM-specific analysis tools.
10. Test permissions in a controlled AWS environment before production deployment.

## 8. Project Scope

This repository contains declarative AWS IAM policy examples and a local JSON validation script.

It focuses on:

- IAM permissions design
- Trust relationship configuration
- Least-privilege access
- Cross-account role assumption
- Permissions boundaries
- AWS workload identity permissions
- JSON syntax validation

No IAM roles, policies, or AWS resources were created or modified as part of this repository.

The IAM configurations have not been validated against a live AWS account.

## Future Improvements

Potential enhancements include:

- AWS IAM Access Analyzer policy validation
- Automated policy security checks
- IAM policy simulation
- CI/CD integration for policy validation
- Terraform-based IAM role provisioning examples
- IAM policy unit testing
- Additional cross-account access scenarios

## Conclusion

This repository demonstrates practical AWS IAM security concepts through organized policy examples.

It highlights least-privilege access, restricted trust relationships, workload-specific permissions, and permission governance.

The goal is to provide reusable examples of IAM security configuration patterns that can be adapted and validated for real AWS environments.
