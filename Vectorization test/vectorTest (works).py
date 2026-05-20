import pandas as pd
import numpy as np
import math




# Load the CSV files with debug options
weather_data = pd.read_csv("Vectorization test/tweather.csv", low_memory=False)
summary_data = pd.read_csv("First Model/summary.csv", low_memory=False)

# Normalize column names to lowercase
weather_data.columns = weather_data.columns.str.lower()
summary_data.columns = summary_data.columns.str.lower()



# Ensure 'year', 'month', 'day' exist or handle missing values
required_columns = {"year", "month", "day"}
if not required_columns.issubset(weather_data.columns) or not required_columns.issubset(summary_data.columns):
    raise ValueError("The required columns ('year', 'month', 'day') are missing in one of the files.")


# Handle missing or invalid values for 'year', 'month', 'day'
summary_data.dropna(subset=["year", "month", "day"], inplace=True)
weather_data.dropna(subset=["year", "month", "day"], inplace=True)

# Ensure columns are converted to integers
summary_data["year"] = summary_data["year"].astype(int)
summary_data["month"] = summary_data["month"].astype(int)
summary_data["day"] = summary_data["day"].astype(int)

weather_data["year"] = weather_data["year"].astype(int)
weather_data["month"] = weather_data["month"].astype(int)
weather_data["day"] = weather_data["day"].astype(int)

# Debug: Check data
#print("Weather Data ", weather_data)
#print("Summary Data ", summary_data)

# Add a new column "fire status" to weather_data, defaulting to 0
weather_data["fire status"] = 0

def CheckIfClossest(fireX, fireY, weatherX, weatherY):
        # Find the distance
        fireDist = np.sqrt((fireX-weatherX)**2 + (fireY-weatherY)**2)

        # Define the list of points

        stationXvals = np.array([42.7694,42.685,43.5611,43.9247,43.6194,42.5769,45.9267,46.0228,45.03,44.6056,42.917992,42.2167,45.2117,43.6728,44.7219,43.3208,44.9406,42.6314,44.9258,45.4586,45.3558,42.7778,43.0019,44.1667,43.5097,43.0194,42.4075,43.34,44.5922,45.5075,44.67,44.35,45.315,43.2192,42.1197,42.7081,43.6806,44.03,42.9533,43.9281,42.5522,45.0275,44.5167,43.5361,45.5528,45.3411,42.2547,44.2525,45.3192])  # x-coordinates
        stationYvals = np.array([-122.0639,-122.3903,-120.2486,-119.5944,-123.9678,-121.8936,-117.5883,-123.2711,-121.6278,-120.6833,-89.373925,-124.0333,-123.7719,-122.6564,-122.0031,-122.1067,-122.4003,-121.5597,-121.1944,-121.4464,-122.6047,-123.7294,-123.7803,-118.4667,-119.2925,-122.0003,-122.1914,-119.8814,-122.4278,-121.7189,-117.9336,-120.13,-122.5675,-123.8428,-122.5633,-118.51,-122.3019,-120.4,-121.5819,-123.8903,-124.0578,-121.9211,-117.2833,-117.8347,-118.0119,-122.5631,-118.9792,-123.4639,-116.8675])  # y-coordinates

        # Compute the distances using vectorized operations
        distances = np.sqrt((stationXvals - fireX)**2 + (stationYvals - fireY)**2)

        #print("Distances:", distances)

        # Find the shortest distance
        shortest_distance = np.min(distances)
        closest_point_index = np.argmin(distances)
        closest_point = (stationXvals[closest_point_index], stationYvals[closest_point_index])

        print(f"Shortest distance: {shortest_distance}")
        print(f"Closest point: {closest_point}")
        print(f"Parsed point: {fireX} {fireY}")

        if(fireDist > shortest_distance):
             return False
        return True

# Iterate over weather_data and update "fire status" based on conditions
print(len(weather_data))
for index, row in weather_data.iterrows():
    #print("weather" + str(index))
    for sindex, srow in summary_data.iterrows():
        '''print("debug")
        print(srow)
        srow[1] = 0
        print(summary_data)'''
        #print("fire" + str(sindex))
        if (srow.iloc[7] == row.iloc[31]) & (srow.iloc[8] == row.iloc[32]) & (srow.iloc[9] == row.iloc[33]):
            '''print(srow.iloc[7])
            print(srow.iloc[8])
            print(srow.iloc[9])
            print(srow.iloc[1])
            print(srow.iloc[2])'''
            print("date found" + str(index) + " " + str(sindex))
            if(CheckIfClossest(srow.iloc[1], srow.iloc[2], row.iloc[2], row.iloc[3])):
                print("Match found")
                weather_data.at[index, "fire status"] = 1
'''
old code
for row in weather_data:
    for srow in summary_data:
        print("row")
        print(summary_data[srow])
        if (srow[7] == row[31]) & (srow[8] == row[32]) & (srow[9] == row[33]):
            if(CheckIfClossest(srow[2]), srow[3], row[1], row[2]):
                weather_data[row][34] = 1
'''


    

# Save the merged data to a new CSV
weather_data.to_csv("vmerged data.csv", index=False)
print(weather_data)
print("Merged data has been saved to 'merged data.csv'")
