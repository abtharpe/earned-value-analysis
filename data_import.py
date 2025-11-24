import pandas as pd
import sqlite3
import eva_calculations

def import_to_database(csv_file: str, db_file: str, table_name: str) -> None:
    """
    Imports data for PV, AC, and EV 
    """
    
    results = read_csv_file(csv_file)
    conn = sqlite3.connect(db_file)
    cur = conn.cursor()

    cur.execute(f"""
        CREATE TABLE IF NOT EXISTS {table_name} (
            Name TEXT,
            "Week 1" INTEGER,
            "Week 2" INTEGER,
            "Week 3" INTEGER,
            "Week 4" INTEGER,
            "Week 5" INTEGER,
            "Week 6" INTEGER,
            "Week 7" INTEGER,
            PRIMARY KEY (Name)
        )
    """)

    for _, row in results.iterrows():
        cur.execute(f"SELECT 1 FROM {table_name} WHERE Name = ? LIMIT 1", (row['Name'],))
        duplicate = cur.fetchone()

        #Checks for repeating names. Does not update existing db data.
        if duplicate: 
            print(f"Data for {table_name} {row['Name']} already exist in database.")
            continue
        else:
            cur.execute(f"""
                INSERT INTO {table_name} (Name, "Week 1", "Week 2", "Week 3", "Week 4", "Week 5", "Week 6", "Week 7")
                Values (?,?,?,?,?,?,?,?)
            """, (
                row['Name'],
                int(row['Week 1']),
                int(row['Week 2']),
                int(row['Week 3']),
                int(row['Week 4']),
                int(row['Week 5']),
                int(row['Week 6']),
                int(row['Week 7'])
    ))

    conn.commit()
    conn.close()

    print()  
    return

def read_csv_file(file_path: str) -> pd.DataFrame:
    """
    Reads a CSV file and returns a pandas DataFrame.

    """
    #Read in the csv file, skipping the first two rows and replacing with better headers.
    dataframe = pd.read_csv(file_path, skiprows=2, header=None, encoding='utf-8-sig')
    dataframe.columns = ['Name', 'Week 1', 'Week 2', 'Week 3', 'Week 4', 'Week 5', 'Week 6', 'Week 7']

    for col in dataframe.columns[1:]:
        dataframe[col] = (
            dataframe[col]
            .astype(str)                 
            .str.replace(r'[^0-9]', '', regex=True) 
            .replace('', '0')             
            .astype(int)
        )

    return dataframe

def main():
    
    db_file = "EVA_data.db"
    ac_file = "AC_data.csv"
    ev_file = "EV_data.csv"
    pv_file = "PV_data.csv"

    try:
        import_to_database(ev_file, db_file, "EV")
        import_to_database(pv_file, db_file, "PV")
        import_to_database(ac_file, db_file, "AC")
    except FileNotFoundError as e:
        print(f"Error: {e.filename} not found.") 

    eva_calculations.cost_variance()
    eva_calculations.schedule_variance()
    eva_calculations.cost_performance_index()
    eva_calculations.schedule_performance_index()
    eva_calculations.complete_performance_index()



if __name__ == "__main__":
    main()