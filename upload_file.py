import pandas as pd
from cred import s3_minio_access_key, s3_minio_secret_key

bucket_name = 'test-local-bucket'
file_name = 'titanic.csv'

df = pd.read_csv('https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv')

df.to_csv(
    path_or_buf=f's3://{bucket_name}/{file_name}',
    index=False,
    escapechar='\\',
    compression='gzip',
    storage_options={
        "key": s3_minio_access_key,
        "secret": s3_minio_secret_key,
        "client_kwargs": {"endpoint_url": "http://localhost:9000"},
    },
)