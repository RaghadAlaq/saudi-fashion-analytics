import pandas as pd
import numpy as np
# --------------------------------------
# CONFIG – you can adjust if you want
# --------------------------------------
START_YEAR = 2022
END_YEAR = 2025
np.random.seed(42)  # reproducible
# 12 Saudi cities (for Tableau maps)
CITY_META = [
   {"City": "Riyadh",   "Region_Group": "Central",  "Climate_Profile": "Riyadh", "Demand_Factor": 1.30},
   {"City": "Buraydah", "Region_Group": "Central",  "Climate_Profile": "Riyadh", "Demand_Factor": 0.95},
   {"City": "Ha'il",    "Region_Group": "Central",  "Climate_Profile": "Abha",   "Demand_Factor": 0.90},
   {"City": "Jeddah",   "Region_Group": "Western",  "Climate_Profile": "Jeddah", "Demand_Factor": 1.20},
   {"City": "Mecca",    "Region_Group": "Western",  "Climate_Profile": "Riyadh", "Demand_Factor": 1.15},
   {"City": "Medina",   "Region_Group": "Western",  "Climate_Profile": "Riyadh", "Demand_Factor": 1.05},
   {"City": "Taif",     "Region_Group": "Western",  "Climate_Profile": "Abha",   "Demand_Factor": 0.95},
   {"City": "Dammam",   "Region_Group": "Eastern",  "Climate_Profile": "Dammam", "Demand_Factor": 1.05},
   {"City": "Khobar",   "Region_Group": "Eastern",  "Climate_Profile": "Dammam", "Demand_Factor": 1.00},
   {"City": "Dhahran",  "Region_Group": "Eastern",  "Climate_Profile": "Dammam", "Demand_Factor": 0.98},
   {"City": "Abha",     "Region_Group": "Southern", "Climate_Profile": "Abha",   "Demand_Factor": 0.90},
   {"City": "Jizan",    "Region_Group": "Southern", "Climate_Profile": "Jeddah", "Demand_Factor": 0.85},
]
# Fashion categories (for more rows + better charts)
CATEGORIES = {
   "Light Summer Dress":    "Light",
   "Casual Abaya":          "Mixed",
   "Formal Abaya":          "Heavy",
   "Streetwear Set":        "Mixed",
   "Evening Dress":         "Heavy",
   "Modest Athleisure":     "Light",
}
# --------------------------------------
# Helper functions
# --------------------------------------
def noisy(x, scale=0.15):
   return max(0, x * (1 + np.random.normal(0, scale)))
def base_temp_and_sandstorms(climate_profile, month):
   if climate_profile == "Riyadh":
       temps = {1: 16, 2: 18, 3: 24, 4: 30, 5: 35, 6: 40,
                7: 42, 8: 41, 9: 38, 10: 30, 11: 24, 12: 18}
       sandstorm_base = {3: 3, 4: 4, 5: 5, 6: 4, 7: 3, 8: 2}.get(month, 1)
   elif climate_profile == "Jeddah":
       temps = {1: 24, 2: 25, 3: 27, 4: 29, 5: 31, 6: 33,
                7: 34, 8: 34, 9: 33, 10: 31, 11: 28, 12: 25}
       sandstorm_base = 0.5
   elif climate_profile == "Dammam":
       temps = {1: 17, 2: 19, 3: 24, 4: 30, 5: 35, 6: 39,
                7: 41, 8: 40, 9: 37, 10: 30, 11: 24, 12: 18}
       sandstorm_base = {3: 2, 4: 3, 5: 4, 6: 4, 7: 3}.get(month, 1)
   else:
       temps = {1: 12, 2: 13, 3: 15, 4: 18, 5: 20, 6: 22,
                7: 23, 8: 23, 9: 21, 10: 18, 11: 15, 12: 13}
       sandstorm_base = 0.2
   return temps[month], sandstorm_base
def humidity_for(climate_profile):
   if climate_profile == "Jeddah":
       return np.clip(65 + np.random.normal(0, 7), 50, 95)
   elif climate_profile == "Dammam":
       return np.clip(55 + np.random.normal(0, 6), 40, 90)
   elif climate_profile == "Abha":
       return np.clip(50 + np.random.normal(0, 5), 35, 85)
   else:
       return np.clip(35 + np.random.normal(0, 5), 20, 70)
# --------------------------------------
# Build date range
# --------------------------------------
dates = pd.date_range(
   start=f"{START_YEAR}-01-01",
   end=f"{END_YEAR}-12-31",
   freq="D"
)
fact_rows = []
# --------------------------------------
# Main generation loop
# --------------------------------------
for current_date in dates:
   year = current_date.year
   month = current_date.month
   day = current_date.day
   month_name = current_date.strftime("%B")
   weekday_name = current_date.strftime("%A")
   is_summer = month in [4, 5, 6, 7, 8, 9]
   is_winter = month in [12, 1, 2]
   for city_info in CITY_META:
       city = city_info["City"]
       region_group = city_info["Region_Group"]
       climate_profile = city_info["Climate_Profile"]
       demand_factor = city_info["Demand_Factor"]
       base_temp, sandstorm_base = base_temp_and_sandstorms(climate_profile, month)
       temperature = base_temp + np.random.normal(0, 1.8)
       humidity = humidity_for(climate_profile)
       sandstorm_prob = min(0.5, max(0.0, sandstorm_base / 20.0))
       sandstorm_flag = int(np.random.rand() < sandstorm_prob)
       event_intensity = 0.0
       if city in ["Riyadh", "Mecca", "Medina"] and month in [10, 11, 12]:
           event_intensity = np.random.uniform(5.5, 9.5)
       if city in ["Jeddah", "Jizan"] and month in [6, 7, 8]:
           event_intensity = max(event_intensity, np.random.uniform(5.5, 9.5))
       if (year == 2024 and month in [4, 6]) or (year == 2025 and month in [3, 5]):
           event_intensity = max(event_intensity, np.random.uniform(4, 8))
       temp_norm = (temperature - 10) / (45 - 10)
       temp_norm = float(np.clip(temp_norm, 0, 1))
       if is_summer:
           summer_trend = 70 + 25 * temp_norm + np.random.normal(0, 5)
       else:
           summer_trend = 30 + 20 * temp_norm + np.random.normal(0, 5)
       if is_winter:
           winter_trend = 70 + 30 * (1 - temp_norm) + np.random.normal(0, 5)
       else:
           winter_trend = 30 + 20 * (1 - temp_norm) + np.random.normal(0, 5)
       abaya_trend = (
           50
           + 10 * demand_factor
           + (7 if sandstorm_flag else 0)
           + np.random.normal(0, 5)
       )
       summer_trend = float(np.clip(summer_trend, 0, 100))
       winter_trend = float(np.clip(winter_trend, 0, 100))
       abaya_trend = float(np.clip(abaya_trend, 0, 100))
       base_market = 2200 * demand_factor
       if weekday_name in ["Thursday", "Friday", "Saturday"]:
           base_market *= 1.15
       base_market *= (0.8 + 0.4 * temp_norm) * (1 + event_intensity / 15)
       for cat_name, fabric_weight in CATEGORIES.items():
           if fabric_weight == "Light":
               temp_factor = 0.6 + 0.8 * temp_norm
           elif fabric_weight == "Heavy":
               temp_factor = 1.2 - 0.7 * temp_norm
           else:
               temp_factor = 0.9 + 0.2 * (0.5 - abs(temp_norm - 0.5))
           event_factor = 1 + (event_intensity / 12)
           if "Abaya" in cat_name:
               trend_factor = 0.8 + (abaya_trend / 150)
           elif "Dress" in cat_name:
               trend_factor = 0.8 + (summer_trend / 180)
           elif "Streetwear" in cat_name or "Athleisure" in cat_name:
               trend_factor = 0.8 + (event_intensity / 10)
           else:
               trend_factor = 1.0
           demand_index = base_market * temp_factor * event_factor * trend_factor
           revenue_sar = noisy(demand_index / 25000.0, scale=0.25) * 10000
           if "Evening Dress" in cat_name:
               avg_price = noisy(900, scale=0.2)
           elif "Formal Abaya" in cat_name:
               avg_price = noisy(650, scale=0.18)
           elif "Casual Abaya" in cat_name:
               avg_price = noisy(450, scale=0.15)
           elif "Streetwear" in cat_name:
               avg_price = noisy(350, scale=0.18)
           elif "Athleisure" in cat_name:
               avg_price = noisy(300, scale=0.18)
           else:
               avg_price = noisy(280, scale=0.18)
           if avg_price <= 0:
               avg_price = 100.0
           units_sold = int(round(max(0, revenue_sar / avg_price)))
           fact_rows.append({
               "Date": current_date.date().isoformat(),
               "Year": year,
               "Month": month,
               "Day": day,
               "Month_Name": month_name,
               "Weekday_Name": weekday_name,
               "City": city,
               "Region_Group": region_group,
               "Country": "Saudi Arabia",
               "Apparel_Category": cat_name,
               "Fabric_Weight": fabric_weight,
               "Temperature_C": round(temperature, 1),
               "Humidity_Pct": round(humidity, 1),
               "Sandstorm_Flag": sandstorm_flag,
               "Event_Intensity": round(event_intensity, 2),
               "Search_Trend_Summerwear": round(summer_trend, 1),
               "Search_Trend_Winterwear": round(winter_trend, 1),
               "Search_Trend_Abaya": round(abaya_trend, 1),
               "Units_Sold": units_sold,
               "Revenue_SAR": round(revenue_sar, 1),
               "Avg_Price_SAR": round(avg_price, 1),
           })
# --------------------------------------
# Create DataFrames & save to CSV
# --------------------------------------
fact_df = pd.DataFrame(fact_rows)
fact_path = "sa_fashion_fact.csv"
fact_df.to_csv(fact_path, index=False)
city_dim_df = pd.DataFrame(CITY_META)
city_dim_df["Country"] = "Saudi Arabia"
city_dim_path = "sa_city_dimension.csv"
city_dim_df.to_csv(city_dim_path, index=False)
print("Fact table saved to:", fact_path)
print("Rows:", len(fact_df), "| Columns:", len(fact_df.columns))
print(fact_df.head())
print("\nCity dimension saved to:", city_dim_path)
print(city_dim_df)
