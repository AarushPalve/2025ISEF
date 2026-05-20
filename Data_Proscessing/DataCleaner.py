import pandas as pd

# Loads the original CSV file
file_path = 'ODF_Fire_Occurrence_Data_2000-2022_20240908.csv'
data = pd.read_csv(file_path)

# Selects specific columns that I can use for the model
selected_columns = ['FireYear', 'Lat_DD', 'Long_DD', 'Sec', 'DistrictCode', 'UnitCode', 'DistFireNumber']
summary_data = data[selected_columns]

# Writes the selected columns to a new CSV file
summary_file_path = 'summary.csv'
summary_data.to_csv(summary_file_path, index=False)

#find data for humidity, vegitation, temperature, etc...
