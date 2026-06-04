import pandas as pd
import numpy as np
import random

# Seed for consistency
np.random.seed(42)
random.seed(42)

sectors = ['Sector 18', 'Sector 62', 'Sector 137', 'Sector 50', 'Sector 76', 'Noida Extension']
cuisines_list = ['North Indian', 'Chinese', 'South Indian', 'Mughlai', 'Healthy/Salads', 'Continental/Café', 'Desserts']

records = []
for i in range(1, 501):  # Generate 500 restaurants
    sector = random.choice(sectors)
    cuisine = random.choice(cuisines_list)
    
    # Intentionally inject a structural market gap: 
    # Make Healthy food and Cafes rare but highly rated in Sector 62 and Sector 137
    if cuisine in ['Healthy/Salads', 'Continental/Café'] and sector in ['Sector 62', 'Sector 137']:
        rating = round(random.uniform(4.3, 4.8), 1)
        reviews_count = random.randint(150, 600)
        cost_for_two = random.randint(500, 900)
    else:
        # Standard distribution for other restaurants
        rating = round(random.uniform(2.8, 4.5), 1)
        reviews_count = random.randint(10, 400)
        cost_for_two = random.randint(200, 1200)
        
    records.append({
        "Restaurant_ID": f"RES_{i:03d}",
        "Name": f"Eats & Treats {i}",
        "Locality": sector,
        "Cuisine": cuisine,
        "Rating": rating,
        "Reviews_Count": reviews_count,
        "Cost_For_Two": cost_for_two,
        "Online_Order": random.choice(['Yes', 'No'])
    })

df = pd.DataFrame(records)
df.to_csv("zomato_noida_raw.csv", index=False)
print("SUCCESS: Generated 'zomato_noida_raw.csv' with 500 local restaurant profiles.")