from aws_cdk import (
    Stack,
    RemovalPolicy,
    aws_s3 as s3,
    CfnOutput, # Import CfnOutput
)
from constructs import Construct


class S3Stack(Stack):

    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)

        bucket = s3.Bucket(
            self,
            "iacm-execution-bucket",
            bucket_name="iacm-execution-bucket",
            versioned=False,
            removal_policy=RemovalPolicy.DESTROY,
            auto_delete_objects=False,
            #encryption=s3.BucketEncryption.S3_MANAGED,
        )

        # Output the bucket ARN
        CfnOutput(self, "S3BucketARN",
            value=bucket.bucket_arn,
            description="The ARN of the S3 bucket",
            export_name="iacm-execution-bucket", # Name for cross-stack reference
        )
