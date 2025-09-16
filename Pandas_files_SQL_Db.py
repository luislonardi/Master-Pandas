# Import Pandas and sqlite3
import pandas as pd
import sqlite3

# Create a Pandas DataFrame, this code can be cut n pasted from the file attached to the video lecture.
Cardata = { "Mercedes": [2, 4, 0, 4, 0, 3], "Ford": [3, 0, 0, 1, 6, 12], "Tata":[9, 3, 4, 1, 0, 0], "Renault":[12, 1, 0, 0, 3, 1]}
Carsales = pd.DataFrame(Cardata)
Carsales.index.rename("Sales place", inplace=True)
Carsales.rename(index={0: "One", 1: "Two", 2: "Three", 3: "Four", 4: "Five", 5: "Six"}, inplace=True)
print(Carsales)

# Conn creates the database and .to_sql creates a "Carsales_table" table in the database
Conn = sqlite3.connect("Carsales.db")
Carsales.to_sql("Carsales_table", Conn, if_exists="replace")  # Use append instead of replace if you want to append Carsales
# on every run of this code snippet rather than replace the same Carsales_table.
del Carsales

# Recreate our Carsales DataFrame by loading everything from the Carsales_table table.
Carsales = pd.read_sql_query("SELECT * FROM Carsales_table", Conn)
print(Carsales)

# Restore indexes to the Pandas DataFrame
Carsales = Carsales.set_index("Sales place")  # This command sets the "index column" as index.
print(Carsales)


