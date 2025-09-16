
# Import the Pandas library
import pandas as pd

# If you already have created a "Carsales.csv" file in the earlier video about Creating DataFrames, load the file to a DataFrame, 
# otherwise use this code to create the DataFrame, cut and paste the code and remove the # signs whereever appropriate.

# Cardata = { "Mercedes": [2, 4, 0, 4, 0, 3], "Ford": [3, 0, 0, 1, 6, 12], # "Tata":[9, 3, 4, 1, 0, 0], "Renault":[12, 1, 0, 0, 3, 1]}
# Carsales = pd.DataFrame(Cardata)
# Carsales.index.rename("Sales place", inplace=True)
# Carsales.rename(index={0: "One", 1: "Two", 2: "Three", 3: "Four", 4: "Five", 5: "Six"}, inplace=True)
# Save the DataFrame to a .csv file
# Carsales.to_csv("Carsales.csv")
# Del(Carsales)
# Now you have a Carsales.csv DataFile to load. 


# Read a .csv to a Pandas DataFrame
Carsales = pd.read_csv("Carsales.csv")
print(Carsales)

# This displays the no-index property of the .csv file. The index has been loaded as a column. 
# Delete the Carsales DataFrame and make a different attempt to load the DataFrame with the index in the right position.
del Carsales

# Read a .csv to Pandas DataFrame, restore index labels and name the index column after loading the DataFrame.
Carsales = pd.read_csv("Carsales.csv", index_col=0)
Carsales.index.rename("Sales place", inplace=True)
print(Carsales)
del Carsales

# Python’s read_csv() function has a huge number of arguments. The most immediately useful is to use a filepath as filename, 
# for example to replace "Carsales.csv" with "X:\...\Documents\Carsales.csv" or a suitable path to its storing location, 
# or to use other delimiters than "," commas using the sep= "string delimiter" instead of the default comma ",".




