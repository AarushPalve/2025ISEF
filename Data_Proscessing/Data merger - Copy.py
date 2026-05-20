import pandas as pd
import numpy as np
import math




# Load the CSV files with debug options
weather_data = pd.read_csv("First model/Modified Weather Data.csv", low_memory=False)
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

X1 = weather_data['latitude']
Y1 = weather_data['longitude']
X2 = summary_data['lat_dd']
Y2 = summary_data['long_dd']
SX = [42.7694,42.685,43.5611,43.9247,43.6194,42.5769,45.9267,46.0228,45.03,44.6056,42.917992,42.2167,45.2117,43.6728,44.7219,43.3208,44.9406,42.6314,44.9258,45.4586,45.3558,42.7778,43.0019,44.1667,43.5097,43.0194,42.4075,43.34,44.5922,45.5075,44.67,44.35,45.315,43.2192,42.1197,42.7081,43.6806,44.03,42.9533,43.9281,42.5522,45.0275,44.5167,43.5361,45.5528,45.3411,42.2547,44.2525,45.3192]
SY = [-122.0639,-122.3903,-120.2486,-119.5944,-123.9678,-121.8936,-117.5883,-123.2711,-121.6278,-120.6833,-89.373925,-124.0333,-123.7719,-122.6564,-122.0031,-122.1067,-122.4003,-121.5597,-121.1944,-121.4464,-122.6047,-123.7294,-123.7803,-118.4667,-119.2925,-122.0003,-122.1914,-119.8814,-122.4278,-121.7189,-117.9336,-120.13,-122.5675,-123.8428,-122.5633,-118.51,-122.3019,-120.4,-121.5819,-123.8903,-124.0578,-121.9211,-117.2833,-117.8347,-118.0119,-122.5631,-118.9792,-123.4639,-116.8675]
Station_names = ["PANHANDLE OREGON, OR US","ZIM OREGON, OR US","BROWNS WELL OREGON, OR US","ALLISON OREGON, OR US","DEAN MOUNTAIN OREGON, OR US","CHILOQUIN OREGON, OR US","EDEN OREGON, OR US","MILLER OREGON, OR US","MOUNT WILSON OREGON, OR US","BOARD HOLLOW OREGON, OR US","OREGON 0.7 SE, WI US","QUAIL PRAIRIE LOOKOUT OREGON, OR US","CEDAR OREGON, OR US","SUGARLOAF OREGON, OR US","BOULDER CREEK OREGON, OR US","CINNAMON OREGON, OR US","HORSE CREEK OREGON, OR US","CALIMUS OREGON, OR US","MUTTON MOUNTAIN OREGON, OR US","POLLYWOG OREGON, OR US","OREGON CITY, OR US","CALVERT PEAK OREGON, OR US","SIGNAL TREE OREGON, OR US","CRANE PRAIRIE OREGON, OR US","SAGE HEN OREGON, OR US","ROVER OREGON, OR US","SELDOM CREEK OREGON, OR US","WAGONTIRE OREGON, OR US","YELLOWSTONE MOUNTAIN OREGON, OR US","BLUE RIDGE OREGON, OR US","BLUE CANYON OREGON, OR US","COLD SPRINGS OREGON, OR US","OREGON CITY 2.5 SE, OR US","BURNT MOUNTAIN OREGON, OR US","BUCKHORN SPRINGS OREGON, OR US","LITTLE MCCOY CREEK OREGON, OR US","FIELDS OREGON, OR US","BADGER CREEK OREGON, OR US","KLAMATH NWR OREGON CALIF., OR US","GOODWIN PEAK OREGON, OR US","AGNESS OREGON, OR US","RED BOX OREGON, OR US","MORGAN MOUNTAIN OREGON, OR US","RED BUTTE OREGON, OR US","LAGRANDE 1 OREGON, OR US","OREGON CITY 1.0 NNW, OR US","BASQUE HILLS OREGON, OR US","VILLAGE CREEK OREGON, OR US","HARL BUTTE OREGON, OR US"]
# Iterate over weather_data and update "fire status" based on conditions
#print(len(weather_data))
for i in range(len(X2)):
    #print(X2)
    distances = np.sqrt((X2.iloc[i] - SX)**2 + (Y2.iloc[i] - SY)**2) #the distance between the fire and all stations
    #print(distances)
    closest_staion_index = np.argmin(distances) #
    #print(Station_names[closest_staion_index], closest_staion_index, distances[closest_staion_index])
    #print(summary_data['year'][i], summary_data['month'][i], summary_data['day'][i])
    for j in range(len(X1)):
        #print(weather_data['name'].iloc[j] , Station_names[closest_staion_index])
        if (weather_data['name'].iloc[j] == Station_names[closest_staion_index]):
            #print("Station found")
            #print(summary_data['day'].index)
            #print(weather_data['year'][j] , summary_data['year'][i] , weather_data['month'][j] , summary_data['month'][i], weather_data['day'][j] , summary_data['day'][i])
            if(weather_data['year'][j] == summary_data['year'][i] and weather_data['month'][j] == summary_data['month'][i]and weather_data['day'][j] == summary_data['day'][i]):
                # Mark the result as 1 if the condition holds
                print("date found")
                if distances[closest_staion_index] == np.min(distances):
                    print("Match found", i , j)
                    weather_data.at[i, "fire status"] = 1
                break
    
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
weather_data.to_csv("new test merged data.csv", index=False)
print(weather_data)
print(sum(weather_data["fire status"]))
print("Merged data has been saved to 'merged data.csv'")
