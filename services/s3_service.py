import uuid
import boto3

from botocore.exceptions import ClientError

from config import Config


class S3Service:

    def __init__(self):

        self.client = boto3.client(
            "s3",
            endpoint_url=Config.S3_ENDPOINT,
            aws_access_key_id=Config.AWS_ACCESS_KEY_ID,
            aws_secret_access_key=Config.AWS_SECRET_ACCESS_KEY,
            region_name=Config.AWS_REGION
        )

    def create_bucket(self):

        try:

            self.client.head_bucket(
                Bucket=Config.S3_BUCKET
            )

        except ClientError:

            self.client.create_bucket(
                Bucket=Config.S3_BUCKET
            )

    def generate_object_key(self, nomor_induk, filename):
        extension = filename.rsplit(".", 1)[1]

        return f"{nomor_induk}/{uuid.uuid4().hex}.{extension}"

    def upload_file(self, file, object_key):
        try:
            self.client.upload_fileobj(
                file,
                Config.S3_BUCKET,
                object_key
            )
            return True

        except ClientError:
            return False

    def download_file(self, object_key):
        try:
            response = self.client.get_object(
                Bucket=Config.S3_BUCKET,
                Key=object_key
            )
            return response["Body"].read()

        except ClientError:
            return None

    def delete_file(self, object_key):
        try:
            self.client.delete_object(
                Bucket=Config.S3_BUCKET,
                Key=object_key
            )
            return True

        except ClientError:
            return False

    def list_files(self):
        try:
            response = self.client.list_objects_v2(
                Bucket=Config.S3_BUCKET
            )
            return response.get("Contents", [])

        except ClientError:
            return []
        
    def allowed_file(self, filename):
        if "." not in filename:
            return False

        ext = filename.rsplit(".", 1)[1].lower()

        return ext in Config.ALLOWED_EXTENSIONS