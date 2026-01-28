from minio import Minio 
from cred import s3_minio_access_key, s3_minio_secret_key

endpoint= 'localhost:9000'
access_key = s3_minio_access_key
secret_key = s3_minio_secret_key

client = Minio(
    endpoint=endpoint,
    access_key=access_key,
    secret_key=secret_key,
    secure=False,
)

client.make_bucket(
    bucket_name='test-local-bucket'
)