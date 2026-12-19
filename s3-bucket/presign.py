import boto3
import urllib.request
import time
import urllib.error

boto_kwargs = dict(
    endpoint_url='http://localhost:4566',
    region_name='us-east-1',
    aws_access_key_id='test',
    aws_secret_access_key='test',
)

s3 = boto3.client('s3', **boto_kwargs)

# Make sure the object exists
s3.create_bucket(Bucket='raw-data')
s3.put_object(
    Bucket='raw-data',
    Key='sales/2024/02/data.csv',
    Body=b'date,region,sales\n2024-02-01,us-east,1200.00\n',
)

# Generate a pre-signed URL valid for 60seconds
url = s3.generate_presigned_url(
    ClientMethod='get_object',
    Params={'Bucket': 'raw-data', 'Key': 'sales/2024/02/data.csv'},
    ExpiresIn=60,
)

print('Pre-signed URL:')
print(url)
'''
# Fetch it with plain HTTP: no AWS credentials needed
with urllib.request.urlopen(url) as resp:
    print('\nContent')
    print(resp.read().decode())
'''

def try_fetch(url, label):
    try:
        with urllib.request.urlopen(url) as resp:
            print(f"[{label}] HTTP {resp.status}")
            print(resp.read().decode())
            return resp.status
    except urllib.error.HTTPerror as e:
        body = e.read().decode(errors="replace")
        print(f"[{label}] HTTP {e.code}")
        print(body)
        return e.code

status_before = try_fetch(url, "before expiry") # expect 200
time.sleep(70)
status_after = try_fetch(url, "after expiry") # expect 403

assert status_before == 200
assert status_after == 403
