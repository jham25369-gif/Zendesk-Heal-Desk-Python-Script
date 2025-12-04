
import requests
from datetime import datetime

# Zendesk credentials and settings
subdomain = 'cendyn1596557081'
email = 'mjha@cendyn.com'
api_token = 'ilYWfNq8FidN3XferJmNk2z0VsmogpnFGO676YfP'
ticket_id = '12844'
custom_field_id = '42935604301723'

# List of dates
dates = ['2025-12-01', '2025-12-08', '2025-12-15', '2025-12-22', '2025-12-29']

# Get the current date
current_date = datetime.now().strftime('%Y-%m-%d')

# Find the next date in the list
next_date = None
for date in dates:
    if date > current_date:
        next_date = date
        break

# Update the custom field if the current date matches
if current_date in dates:
    url = f'https://{subdomain}.zendesk.com/api/v2/tickets/{ticket_id}.json'
    headers = {
        'Content-Type': 'application/json',
        'Authorization': f'Basic {email}/token:{api_token}'
    }
    data = {
        'ticket': {
            'custom_fields': [
                {
                    'id': custom_field_id,
                    'value': next_date
                }
            ]
        }
    }
    response = requests.put(url, json=data, headers=headers)
    if response.status_code == 200:
        print('Date updated successfully')
    else:
        print('Failed to update date')
