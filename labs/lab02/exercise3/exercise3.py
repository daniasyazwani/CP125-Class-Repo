
def get_rate_per_kg(destination):
    if destination == "Domestic":
        rate = 5.0
    else:
        rate = 15.00
    return rate
     
def get_express_charge(is_express):
    if is_express == True:
        charge = 10.0
    else: 
        charge = 0
    return charge

def calculate_shipping_quote(weight, destination, is_express):
    rate = get_rate_per_kg(destination)
    express_charge = get_express_charge(is_express)
    return (weight * rate) + express_charge

print(calculate_shipping_quote(30,"Domestic","True"))
      