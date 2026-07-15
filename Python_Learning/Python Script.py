1. Core Use Cases
Infrastructure Provisioning Automate creation and teardown of VMs, containers, networking, and IAM roles.

Configuration Management Ensure servers and services stay in a desired state using declarative scripts.

Monitoring & Alerting Pull metrics, check logs, and trigger notifications (Slack, email) on anomalies.

CI/CD Automation Orchestrate build tests, deployments, rollback logic, and artifact storage.

Cost & Compliance Tag resources, generate spending reports, enforce security policies.

-----------------------------------------------------------------------------------------------
3. Sample Script Templates
3.1 EC2 Auto-Scheduler

#!/usr/bin/env python3
import boto3
import datetime

def stop_instances(tag_key, tag_value):
    ec2 = boto3.client('ec2')
    filters = [{'Name': f'tag:{tag_key}', 'Values': [tag_value]}]
    instances = ec2.describe_instances(Filters=filters)
    ids = [i['InstanceId'] for r in instances['Reservations'] for i in r['Instances']
           if i['State']['Name'] == 'running']
    if ids:
        ec2.stop_instances(InstanceIds=ids)
        print(f"Stopped instances: {ids}")

if __name__ == "__main__":
    now = datetime.datetime.utcnow().hour
    if 18 <= now or now < 8:
        stop_instances('Environment', 'dev')
		

What it does: Stops “dev” EC2s outside working hours
How to extend: Add start logic, Slack alerts, parameterize via CLI


-----------------------------------------------------------------------------------------------

3.2 S3 Lifecycle Reporter

#!/usr/bin/env python3
import boto3
import csv
from datetime import datetime, timedelta

def list_old_objects(bucket, days=30):
    s3 = boto3.client('s3')
    cutoff = datetime.now(tz=None) - timedelta(days=days)
    paginator = s3.get_paginator('list_objects_v2')
    with open('old_objects.csv', 'w', newline='') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(['Key', 'LastModified', 'Size'])
        for page in paginator.paginate(Bucket=bucket):
            for obj in page.get('Contents', []):
                if obj['LastModified'] < cutoff:
                    writer.writerow([obj['Key'], obj['LastModified'], obj['Size']])

if __name__ == "__main__":
    list_old_objects(bucket='my-app-logs', days=60)


What it does: Exports objects older than 60 days to CSV
How to extend: Tag stale objects or trigger lifecycle rules

-----------------------------------------------------------------------------------------------

1. Stop EC2 Instances by Tag & Stamp Stop Time

#!/usr/bin/env python3
import boto3
from datetime import datetime, timezone

def stop_and_tag_instances(region, tag_key, tag_value):
    ec2 = boto3.client('ec2', region_name=region)
    # Find running instances matching tag
    filters = [
        {'Name': f'tag:{tag_key}', 'Values': [tag_value]},
        {'Name': 'instance-state-name', 'Values': ['running']}
    ]
    resp = ec2.describe_instances(Filters=filters)
    ids = [
        inst['InstanceId']
        for res in resp['Reservations']
        for inst in res['Instances']
    ]
    if not ids:
        print("No matching running instances found.")
        return

    # Stop instances
    ec2.stop_instances(InstanceIds=ids)
    print(f"Stopping instances: {ids}")

    # Tag with STOPPED_AT timestamp
    timestamp = datetime.now(timezone.utc).isoformat()
    ec2.create_tags(Resources=ids, Tags=[{'Key': 'STOPPED_AT', 'Value': timestamp}])
    print(f"Tagged instances with STOPPED_AT={timestamp}")

if __name__ == "__main__":
    stop_and_tag_instances(region="us-east-1", tag_key="Environment", tag_value="dev")


Scans for running EC2s with Environment=dev
Stops them and tags each with the UTC stop timestamp

-----------------------------------------------------------------------------------------------

2. List & Optionally Delete Unattached EBS Volumes
#!/usr/bin/env python3
import boto3

def find_orphan_volumes(region, days_unused=7, delete=False):
    ec2 = boto3.client('ec2', region_name=region)
    vols = ec2.describe_volumes(Filters=[{'Name': 'status', 'Values': ['available']}])
    orphans = []

    for vol in vols['Volumes']:
        # If the volume’s CreateTime is older than threshold, mark it
        delta_days = (datetime.now(vol['CreateTime'].tzinfo) - vol['CreateTime']).days
        if delta_days >= days_unused:
            orphans.append(vol['VolumeId'])

    if not orphans:
        print("No orphaned volumes found.")
        return

    print(f"Found orphaned volumes: {orphans}")
    if delete:
        ec2.delete_volume(VolumeId=orphans)
        print(f"Deleted volumes: {orphans}")

if __name__ == "__main__":
    from datetime import datetime
    # Set delete=True to actually remove them
    find_orphan_volumes(region="us-west-2", days_unused=14, delete=False)

Detects available EBS volumes older than 14 days
Prints their IDs; change delete=True to purge

-----------------------------------------------------------------------------------------------
Rotate EBS Snapshots (Keep N Most Recent)

#!/usr/bin/env python3
import boto3

def rotate_snapshots(region, volume_id, keep_last=5):
    ec2 = boto3.client('ec2', region_name=region)
    snaps = ec2.describe_snapshots(
        Filters=[{'Name': 'volume-id', 'Values': [volume_id]}],
        OwnerIds=['self']
    )['Snapshots']

    # Sort by StartTime descending
    snaps_sorted = sorted(snaps, key=lambda s: s['StartTime'], reverse=True)
    to_delete = snaps_sorted[keep_last:]

    if not to_delete:
        print("No snapshots to delete.")
        return

    for snap in to_delete:
        ec2.delete_snapshot(SnapshotId=snap['SnapshotId'])
        print(f"Deleted snapshot: {snap['SnapshotId']}")

if __name__ == "__main__":
    rotate_snapshots(region="ap-south-1", volume_id="vol-0123456789abcdef0", keep_last=3)


Keeps the 3 newest snapshots of a given EBS volume
Deletes older snapshots automatically

-----------------------------------------------------------------------------------------------
4. Bulk Update Tags Across EC2 & EBS Resources

#!/usr/bin/env python3
import boto3

def bulk_tag_resources(region, resource_ids, tags):
    ec2 = boto3.client('ec2', region_name=region)
    ec2.create_tags(Resources=resource_ids, Tags=tags)
    print(f"Applied tags {tags} to resources {resource_ids}")

if __name__ == "__main__":
    region = "eu-central-1"
    # Combine EC2 instance IDs + EBS volume IDs
    resources = ["i-0abc123def456ghij", "vol-0klm789nop012qrstu"]
    tags_to_apply = [
        {"Key": "CostCenter", "Value": "CC1234"},
        {"Key": "Owner", "Value": "alice@example.com"}
    ]
    bulk_tag_resources(region, resources, tags_to_apply)


Updates multiple resource types in one API call
Ideal for enforcing cost-center or owner metadata

-----------------------------------------------------------------------------------------------
5. Identify Resources Missing Required Tags

#!/usr/bin/env python3
import boto3

REQUIRED_TAGS = {"Team", "Project"}

def find_untagged(region):
    ec2 = boto3.client('ec2', region_name=region)
    instances = ec2.describe_instances()  
    missing = []

    for res in instances['Reservations']:
        for inst in res['Instances']:
            present = {t['Key'] for t in inst.get('Tags', [])}
            if not REQUIRED_TAGS.issubset(present):
                missing.append(inst['InstanceId'])

    if missing:
        print("Instances missing tags:", missing)
    else:
        print("All instances have required tags.")

if __name__ == "__main__":
    find_untagged(region="us-east-2")


Scans EC2 instances for tag completeness
Lists instances missing any tags from REQUIRED_TAGS