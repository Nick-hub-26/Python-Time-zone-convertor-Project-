from datetime import datetime
from zoneinfo import ZoneInfo

print("-----------------------")
print("  Time Zone Convertor")
print("-----------------------")

friendly_zones = {
    #USA
    "ET": "America/New_York",
    "EST": "America/New_York",
    "CST": "America/Chicago",
    "MST": "America/Denver",
    "PST": "America/Los_Angeles",
    
    #Europe
    "GMT": "Europe/London",
    "CET": "Europe/Paris",
    "EET": "Europe/Helsinki",

    #Asia
    "IST": "Asia/Kolkata",
    "CST-Asia": "Asia/Shanghai",
    "JST": "Asia/Tokyo",
    
    #Australia
    "AEST": "Australia/Sydney",
    }

#input requests
source_tz = input(f"Enter source timezone: ").upper()
target_tz = input(f"Enter target timezone: ").upper()
time_str = input("Enter time in source timezone (HH:MM): ")

#validate zones
if source_tz not in friendly_zones or target_tz not in friendly_zones:
    raise ValueError("Invalid timezone entered!")

#parse and localize
source_time = datetime.strptime(time_str, "%H:%M")
source_time = source_time.replace(tzinfo=ZoneInfo(friendly_zones[source_tz]))

#convert
target_time = source_time.astimezone(ZoneInfo(friendly_zones[target_tz]))
print(f"\n{time_str} {source_tz} = {target_time.strftime('%H:%M')} {target_tz}")
