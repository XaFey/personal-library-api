import boto3

def backup_to_s3():
    s3 = boto3.client('s3')
    s3.upload_file('library.db', 'library-db-backup', 'library.db', 'library-db-backup-454283816153-us-east-2-an')
    print("Database backed up to S3")

