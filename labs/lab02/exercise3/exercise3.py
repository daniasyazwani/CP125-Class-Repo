
def get_rate_per_kg(destination):
    rate = 0.0
    if destination == "Domestic":
        rate = 5.0
    else:
        rate = 15.00
    return rate
     

def get_express_charge(is_express):
    charge = 0.0
    if is_express == True:
        charge = 10.0
    return charge

def calculate_shipping_quote(weight, destination, is_express):
    return (weight * rate) + express_charge

print(calculate_delivery_cost(1,))

