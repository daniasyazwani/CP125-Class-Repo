# Lab 01 Exercise 4: Dynamic Parking Rate
def get_hourly_rate(vehicle_type,hour):
    is_night = hour in (22,23,0,1,2,3,4,5,6)

    if vehicle_type == "Electric":
        return 2.00
    elif vehicle_type == "Hybrid":
        if is_night:
            return 2.00
        else: 
            return 5.00
    else:
        return 5.00

print(get_hourly_rate("Hybrid",23))
print(get_hourly_rate("Hybrid",13))
print(get_hourly_rate("Sedan",2))