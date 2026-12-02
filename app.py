#!/usr/bin/env python3
import aws_cdk as cdk

from stacks.s3_stack import S3Stack
from stacks.sqs_stack import SQSStack
# from stacks.ec2_stack import EC2Stack

app = cdk.App()
S3Stack(app, "ExecutionS3Stack")
SQSStack(app, "ExecutionSQSStack")
# EC2Stack(app, "EC2Stack")

app.synth()
