import boto3

print("=" * 60)
print("   AWS COST OPTIMIZER - WASTE DETECTOR")
print("=" * 60)

ec2 = boto3.client('ec2', region_name='ap-south-1')

total_waste = 0

# ---- CHECK 1: EC2 Instances ----
print("\n📌 CHECK 1: EC2 Instances")
print("-" * 40)
instances = ec2.describe_instances()
instance_count = 0
for reservation in instances['Reservations']:
    for instance in reservation['Instances']:
        iid   = instance['InstanceId']
        itype = instance['InstanceType']
        state = instance['State']['Name']
        print(f"  Instance: {iid} | Type: {itype} | State: {state}")
        instance_count += 1
if instance_count == 0:
    print("  ✅ No EC2 instances found!")

# ---- CHECK 2: Unattached EBS Volumes ----
print("\n📌 CHECK 2: Unattached EBS Volumes")
print("-" * 40)
volumes = ec2.describe_volumes(
    Filters=[{'Name': 'status', 'Values': ['available']}]
)
if not volumes['Volumes']:
    print("  ✅ No unattached volumes found!")
else:
    for vol in volumes['Volumes']:
        size = vol['Size']
        vid  = vol['VolumeId']
        waste = size * 0.10
        total_waste += waste
        print(f"  ⚠️  WASTE! Volume {vid} | {size}GB unattached!")
        print(f"      💰 Wasting: ${waste:.2f}/month")

# ---- CHECK 3: Unused Elastic IPs ----
print("\n📌 CHECK 3: Unused Elastic IPs")
print("-" * 40)
eips = ec2.describe_addresses()
unused = [e for e in eips['Addresses'] if 'AssociationId' not in e]
if not unused:
    print("  ✅ No unused Elastic IPs!")
else:
    for eip in unused:
        total_waste += 3.60
        print(f"  ⚠️  WASTE! IP {eip['PublicIp']} reserved but unused!")
        print(f"      💰 Wasting: $3.60/month")

# ---- CHECK 4: SIMULATED WASTE (for demo) ----
print("\n📌 CHECK 4: SIMULATED TEST DATA (Demo Mode)")
print("-" * 40)
simulated = [
    {"id": "i-0abc123demo1", "type": "t3.large",  "cpu": 2,  "waste": 45.00},
    {"id": "i-0abc123demo2", "type": "t3.medium", "cpu": 1,  "waste": 22.50},
    {"id": "vol-demo001",    "type": "EBS 100GB",  "cpu": 0,  "waste": 10.00},
    {"id": "52.66.x.x",      "type": "Elastic IP", "cpu": 0,  "waste": 3.60},
]
for item in simulated:
    total_waste += item['waste']
    print(f"  ⚠️  WASTE FOUND! Resource: {item['id']}")
    print(f"      Type: {item['type']} | 💰 Wasting: ${item['waste']:.2f}/month")

# ---- SAVINGS SUMMARY ----
print("\n" + "=" * 60)
print("   💰 SAVINGS REPORT")
print("=" * 60)
print(f"  Total monthly waste detected : ${total_waste:.2f}")
print(f"  Total yearly waste detected  : ${total_waste * 12:.2f}")
print("\n  RECOMMENDATIONS:")
print("  1. Stop or downsize idle EC2 instances")
print("  2. Delete unattached EBS volumes")
print("  3. Release unused Elastic IPs")
print("  4. Use Reserved Instances for predictable workloads")
print("=" * 60)
print("  SCAN COMPLETE!")
print("=" * 60)