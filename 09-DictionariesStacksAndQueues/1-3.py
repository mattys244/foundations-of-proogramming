# Create a dictionary with 6 key-value pairs
mobile = {
    "OS": "iOS",
    "brand": "Apple",
    "model": "iPhone 15 Pro Max",
    "screen_size": 6.7,
    "refresh_rate_hz": 120,
    "water_resistant": True
}

# Loop through each key-value pair using .items()
for key, value in mobile.items():
    print(f"{key} : {value}")
