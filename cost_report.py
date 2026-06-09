import boto3
from datetime import datetime, timedelta

# Connect to AWS Cost Explorer
client = boto3.client('ce', region_name='ap-south-1')

# Get today and 30 days ago
end_date = datetime.today().strftime('%Y-%m-%d')
start_date = (datetime.today() - timedelta(days=30)).strftime('%Y-%m-%d')

print(f"Fetching costs from {start_date} to {end_date}")
print("-" * 50)

# Pull cost data grouped by service
response = client.get_cost_and_usage(
    TimePeriod={
        'Start': start_date,
        'End': end_date
    },
    Granularity='MONTHLY',
    Metrics=['UnblendedCost'],
    GroupBy=[
        {
            'Type': 'DIMENSION',
            'Key': 'SERVICE'
        }
    ]
)

# Print results
total = 0
for result in response['ResultsByTime']:
    for group in result['Groups']:
        service = group['Keys'][0]
        cost = float(group['Metrics']['UnblendedCost']['Amount'])
        if cost > 0:
            print(f"Service: {service:50} Cost: ${cost:.4f}")
            total += cost

print("-" * 50)
print(f"TOTAL COST (last 30 days): ${total:.4f}")