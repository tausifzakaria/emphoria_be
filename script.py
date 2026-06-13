import os
import django

os.environ.setdefault(
    "DJANGO_SETTINGS_MODULE",
    "emphoria_be.settings"
)

django.setup()
from home.models import RegionServed

locations = [
    {"name": "Cuttack", "state": "Odisha", "lat": "20.462", "lng": "85.879", "type": "project", "desc": "Distribution Network", "projects": "8"},
    {"name": "Angul", "state": "Odisha", "lat": "20.840", "lng": "85.097", "type": "project", "desc": "Transmission Line", "projects": "5"},
    {"name": "Sambalpur", "state": "Odisha", "lat": "21.467", "lng": "83.965", "type": "project", "desc": "Rural Electrification", "projects": "6"},
    {"name": "Jaipur", "state": "Rajasthan", "lat": "26.912", "lng": "75.787", "type": "project", "desc": "132 kV Transmission", "projects": "4"},
    {"name": "Jodhpur", "state": "Rajasthan", "lat": "26.293", "lng": "73.053", "type": "project", "desc": "Solar EPC", "projects": "3"},
    {"name": "Ahmedabad", "state": "Gujarat", "lat": "23.022", "lng": "72.571", "type": "project", "desc": "Grid Connectivity", "projects": "5"},
    {"name": "Bhopal", "state": "Madhya Pradesh", "lat": "23.259", "lng": "77.412", "type": "project", "desc": "50 MW Solar Plant", "projects": "4"},
    {"name": "Indore", "state": "Madhya Pradesh", "lat": "22.718", "lng": "75.857", "type": "project", "desc": "Substation EPC", "projects": "3"},
    {"name": "Lucknow", "state": "Uttar Pradesh", "lat": "26.846", "lng": "80.946", "type": "project", "desc": "Urban Distribution", "projects": "6"},
    {"name": "Varanasi", "state": "Uttar Pradesh", "lat": "25.317", "lng": "83.007", "type": "project", "desc": "Smart Metering", "projects": "4"},
    {"name": "Pune", "state": "Maharashtra", "lat": "18.520", "lng": "73.856", "type": "project", "desc": "Industrial Substation", "projects": "5"},
    {"name": "Nagpur", "state": "Maharashtra", "lat": "21.145", "lng": "79.088", "type": "project", "desc": "HT Line Construction", "projects": "3"},
    {"name": "Hyderabad", "state": "Telangana", "lat": "17.385", "lng": "78.486", "type": "project", "desc": "Distribution Upgrade", "projects": "4"},
    {"name": "Chennai", "state": "Tamil Nadu", "lat": "13.083", "lng": "80.270", "type": "project", "desc": "Renewable Energy", "projects": "3"},
    {"name": "Kolkata", "state": "West Bengal", "lat": "22.572", "lng": "88.363", "type": "project", "desc": "EPC Projects", "projects": "5"},
    {"name": "Raipur", "state": "Chhattisgarh", "lat": "21.251", "lng": "81.631", "type": "project", "desc": "Power Distribution", "projects": "4"},
]

for location in locations:
    obj, created = RegionServed.objects.get_or_create(
        name=location["name"],
        state=location["state"],
        defaults={
            "lat": location["lat"],
            "lng": location["lng"],
            "type": location["type"],
            "desc": location["desc"],
            "projects": location["projects"],
        }
    )

    if created:
        print(f"✅ Created: {location['name']}")
    else:
        print(f"⚠️ Already Exists: {location['name']}")

print("\n🎉 All locations imported successfully!")