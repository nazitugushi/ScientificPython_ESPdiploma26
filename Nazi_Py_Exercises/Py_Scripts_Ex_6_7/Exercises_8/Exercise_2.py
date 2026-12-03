
import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("cars.csv") # 1. Read the CSV file
#print(data)
data1 = data.drop("Model", axis='columns') # remove the "Model" column
#print(data1)
data["Price"] = [8000, 6500, 7000, 6800, 7500, 7300, 7000, 9000, 6500, 7800] # Add a new column called Price with the following values: 8000, 6500, 7000, 6800, 7500, 7300, 7000, 9000, 6500, 7800
print(data)
average_length = data["Length"].mean()  # average Length of all the vehicles
print("Average of Length", average_length)
median_of_price = data["Price"].median()
print("Median of Price", median_of_price) # median Price of all the vehicles.
new_data = data[data["Price"] > 7000]
print(new_data) # Create a new dataframe that only contains the rows where the Price is greater than 7000.
data_sorted = new_data.sort_values(by="Price", ascending=False) # Sort the dataframe in descending order by the Price column.
print(data_sorted)
