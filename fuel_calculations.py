

def fuel_calculator(distance_km, consumption_per_100km, fuel_price):

    # Calculate litres needed
    litres_needed = (distance_km / 100) * consumption_per_100km

    # Calculate total cost
    total_cost = litres_needed * fuel_price

    return litres_needed, total_cost