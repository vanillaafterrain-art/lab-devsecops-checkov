from checkov.common.models.enums import CheckResult, CheckCategories
from checkov.terraform.checks.resource.base_resource_check import BaseResourceCheck


class S3RequiredTagsCheck(BaseResourceCheck):
    def __init__(self):
        super().__init__(
            name="Pastikan S3 bucket memiliki tag owner dan environment",
            id="CKV_CUSTOM_S3_1",
            categories=[CheckCategories.GENERAL_SECURITY],
            supported_resources=["aws_s3_bucket"],
        )

    def scan_resource_conf(self, conf):
        tags = conf.get("tags", [{}])
        if isinstance(tags, list):
            tags = tags[0] if tags else {}
        if isinstance(tags, dict) and {"owner", "environment"}.issubset(tags.keys()):
            return CheckResult.PASSED
        return CheckResult.FAILED


check = S3RequiredTagsCheck()
