# Import the Pandas library
import pandas as pd

# Create a Pandas DataFrame. This code is attached to the video lecture and can be downloaded and cut and pasted. 
# Or if this or a similar file was saved in an earlier video lecture, the saved file can be loaded at line #14
Cardata = { "Mercedes": [2, 4, 0, 4, 0, 3], "Ford": [3, 0, 0, 1, 6, 12], "Tata":[9, 3, 4, 1, 0, 0], "Renault":[12, 1, 0, 0, 3, 1]}
Carsales = pd.DataFrame(Cardata)
Carsales.index.rename("Sales place", inplace=True)
Carsales.rename(index={0: "One", 1: "Two", 2: "Three", 3: "Four", 4: "Five", 5: "Six"}, inplace=True)
# Save a DataFrame to .xlsx format
Carsales.to_excel("Carsales.xlsx")
del(Carsales)

# Read the Carsales.xlsx to a Pandas DataFrame
Carsales = pd.read_excel("Carsales.xlsx")
print(Carsales)
# This resulted in a DataFrame without an Index. Let's delete and redo.
del Carsales

# Read a .xlsx to Pandas DataFrame, restore index labels and name the index column
Carsales = pd.read_excel("Carsales.xlsx", index_col=0)
print(Carsales)


# Write every DataFrame column into its own Excel file Spreadsheet. Please not that this
# is just a simple way to create a workbook with many spreadsheets.
with pd.ExcelWriter("Carsales2.xlsx") as Xlxs_writer: 
    for columns in Carsales.columns: 
        Carsales[columns].to_excel(Xlxs_writer, sheet_name=columns)

# Read the spreadsheets back to DataFrame format
Carsales2 = pd.read_excel("Carsales2.xlsx", index_col=0, sheet_name=["Mercedes", "Ford", "Tata", "Renault"])
print(Carsales2)
# The resulting solution is not satisfactory

# This code reconstructs the spreadsheets into a satisfactory Carsales3 DataFrame with the aid of Pandas concat()
# function used on a column basis (axis=1) instead of a row basis (default axis=0).
Carsales3 = pd.DataFrame()

for values in Carsales2.values():
    print(type(values))
    print(values)
    Carsales3 = pd.concat([Carsales3, pd.DataFrame.from_dict(values)], axis=1)

print(Carsales3)
