#Consider a dataset of employee records that is available with an HR team in a CSV file. As a Data Engineer, you are required to create the database called STAFF and load the contents of the CSV file as a table called INSTRUCTORS



##DATABASE INITIATION
import sqlite3
import pandas as pd


# Create a connection to the SQLite database (or create it if it doesn't exist)
conn = sqlite3.connect('STAFF.db')

#Creating and loading the data
#To create a table in the database, you first need to have the attributes of the required table. Attributes are columns of the table. Along with their names, the knowledge of their data types are also required
table_name = 'INSTRUCTOR'
attribute_list = ['ID', 'FNAME', 'LNAME', 'CITY', 'CCODE']

file_path = 'INSTRUCTOR.csv'
df = pd.read_csv(file_path, names = attribute_list)
print(df)

#Load the data into the database/a table in the database. The pandas library provides a convenient method called to_sql() to load data from a DataFrame into a SQL database. This method takes the name of the table, the database connection, and some additional parameters to specify how to handle existing data in the table.
df.to_sql(table_name, conn, if_exists = 'replace', index =False)
print('Table is ready')

#Running basic queries on data
#--Viewing all data in the table
query_statement = f"SELECT * FROM {table_name}"
query_output = pd.read_sql(query_statement, conn)
print(query_statement)
print(query_output)

#--Viewing only the FNAME of the data
query_statement = f"SELECT FNAME FROM {table_name}"
query_output = pd.read_sql(query_statement, conn)
print(query_statement)
print(query_output)

#--Viewing the total number of entries
query_statement = f"SELECT COUNT(*) FROM {table_name}"
query_output = pd.read_sql(query_statement, conn)
print(query_statement)
print(query_output)



##Appending new data to the existing table
data_dict = {'ID' : [100],
            'FNAME' : ['John'],
            'LNAME' : ['Doe'],
            'CITY' : ['Paris'],
            'CCODE' : ['FR']}
data_append = pd.DataFrame(data_dict)
data_append.to_sql(table_name, conn, if_exists = 'append', index = False)
print('New data appended successfully')

conn.close()

##Viewing the updated total number of entries
query_statement = f"SELECT COUNT(*) FROM {table_name}"
query_output = pd.read_sql(query_statement, conn)
print(query_statement)
print(query_output)