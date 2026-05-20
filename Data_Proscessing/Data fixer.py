'''import pandas as pd

# Load the CSV file
input_file = "Raw_Data/Weather data.csv"
output_file = "First model/Modified.csv"

# Read the CSV into a DataFrame
df = pd.read_csv(input_file)

# Split the 'date' column into separate columns
df[['year', 'month', 'day']] = df['DATE'].str.split('-', expand=True)

# Drop the original 'date' column 
df = df.drop(columns=['DATE'])

# Save the modified DataFrame to a new CSV file
df.to_csv(output_file, index=False)

print(f"Modified CSV saved as '{output_file}'") '''

#^was to filter below is to add the date and time to summary


import pandas as pd

# Load the Original data CSV
original_data = pd.read_csv("Raw_Data/ODF_Fire_Occurrence_Data_2000-2022_20240908.csv")

# Extract the Ign_Date_Time column
ign_date_time = original_data['Ign_DateTime']

# Convert the Ign_Date_Time column to datetime format
ign_date_time = pd.to_datetime(ign_date_time, format='%m/%d/%Y %I:%M:%S %p')

# Extract Year, Month, and Day into separate columns
original_data['Year'] = ign_date_time.dt.year
original_data['Month'] = ign_date_time.dt.month
original_data['Day'] = ign_date_time.dt.day

# Load the summary CSV
summary_data = pd.read_csv("First model/summary.csv")

# Append the Year, Month, and Day columns to the summary CSV
summary_data = pd.concat([summary_data, original_data[['Year', 'Month', 'Day']]], axis=1)

# Save the updated summary data back to summary.csv
summary_data.to_csv("First model/summary.csv", index=False)

print("Year, Month, and Day columns appended successfully!")

