import boto3
import os


LOCAL_FOLDER = "/opt/airflow/data"
BUCKET_NAME = "your-bucket-name"
S3_FOLDER = "raw/"


def upload_files():

    s3 = boto3.client("s3")

    for file in os.listdir(LOCAL_FOLDER):

        file_path = os.path.join(
            LOCAL_FOLDER,
            file
        )

        s3.upload_file(
            file_path,
            BUCKET_NAME,
            S3_FOLDER + file
        )

        print(f"Uploaded {file}")


if __name__ == "__main__":
    upload_files()