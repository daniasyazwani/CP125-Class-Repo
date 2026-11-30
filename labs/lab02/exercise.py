def calculate_fare(distance):
    base_fare = 3.00
    rate_per_km = 0.80
    return base_fare + rate_per_km * distance

# Now the fare is worked out in one place and reused
print(f"Trip 1 (5 km): RM{calculate_fare(5):.2f}")
print(f"Trip 2 (12 km): RM{calculate_fare(12):.2f}")
print(f"Trip 3 (8 km): RM{calculate_fare(8):.2f}")