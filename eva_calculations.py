"""
Write Python code that reads data from your SQLite database and calculates the following metrics for each week and task:
- Cost Variance (CV = EV - AC)
- Schedule Variance (SV = EV - PV)
- Cost Performance Index (CPI = EV/AC)
- Schedule Performance Index (SPI = EV/PV)
- To-Complete Performance Index (TCPI = (BAC - EV)/(BAC - AC)), assuming the Budget at Completion (BAC) is the total planned value at the end of week 7.
Your script should store these calculated metrics clearly in a pandas DataFrame and export them into a file named EVA_Analysis.csv.
"""
import sqlite3
import pandas as pd

db_file = "EVA_data.db"
conn = sqlite3.connect(db_file)

ev_df = pd.read_sql_query("SELECT * FROM EV", conn)
ac_df = pd.read_sql_query("SELECT * FROM AC", conn)
pv_df = pd.read_sql_query("SELECT * FROM PV", conn)
weeks = ['Week 1', 'Week 2', 'Week 3', 'Week 4', 'Week 5', 'Week 6', 'Week 7']

#Cost Variance (CV = EV - AC)
def cost_variance():
    print(f"{'Cost Variance':<20}", end='')
    for week in weeks:
        print(f"{week:<10}", end='')
    print()

    for index, ev_row in ev_df.iterrows():
        task_name = ev_row['Name']
        for index, ac_row in ac_df.iterrows():
            if task_name != ac_row['Name']:
                continue
            else:
                print(f"{task_name:<20}", end='')

                for week in weeks:
                    cv_value = ev_row[week] - ac_row[week]
                    print(f"{cv_value:<10}", end='')
                print()
    print()

#Schedule Variance (SV = EV - PV)
def schedule_variance():
    print(f"{'Schedule Variance':<20}", end='')
    for week in weeks:
        print(f"{week:<10}", end='')
    print()

    for index, ev_row in ev_df.iterrows():
        task_name = ev_row['Name']
        for index, pv_row in pv_df.iterrows():
            if task_name != pv_row['Name']:
                continue
            else:
                print(f"{task_name:<20}", end='')

                for week in weeks:
                    sv_value = ev_row[week] - pv_row[week]
                    print(f"{sv_value:<10}", end='')
                print()
    print()

#Cost Performance Index (CPI = EV/AC)
def cost_performance_index():
    print(f"{'Cost Performance Variance':<30}", end='')
    for week in weeks:
        print(f"{week:<10}", end='')
    print()

    for index, ev_row in ev_df.iterrows():
        task_name = ev_row['Name']
        for index, ac_row in ac_df.iterrows():
            if task_name != ac_row['Name']:
                continue
            else:
                print(f"{task_name:<30}", end='')

                for week in weeks:
                    #Check for 0 value to skip division by zero.
                    if ac_row[week] == 0:
                        cpi_value = "---"
                    else:
                        cpi_value = ev_row[week] / ac_row[week]

                    #Conditional printing to fill gaps in table
                    if ac_row[week] == 0:
                        print(f"{'---':<10}", end='')
                    else:
                        cpi_value = ev_row[week] / ac_row[week]
                        print(f"{cpi_value:<10.2f}", end='')
                print()
    print()

#Schedule Performance Index (SPI = EV/PV)
def schedule_performance_index():
    print(f"{'Schedule Performance Variance':<35}", end='')
    for week in weeks:
        print(f"{week:<10}", end='')
    print()

    for index, ev_row in ev_df.iterrows():
        task_name = ev_row['Name']
        for index, ac_row in ac_df.iterrows():
            if task_name != ac_row['Name']:
                continue
            else:
                print(f"{task_name:<35}", end='')

                for week in weeks:
                    cv_value = ev_row[week] - ac_row[week]
                    print(f"{cv_value:<10}", end='')
                print()
    print()

#To-Complete Performance Index (TCPI = (BAC - EV)/(BAC - AC)), assuming the Budget at Completion (BAC) is the total planned value at the end of week 7.
def complete_performance_index():
    print(f"{'Complete Cost Performance Variance':<40}", end='')
    for week in weeks:
        print(f"{week:<10}", end='')
    print()

    for index, ev_row in ev_df.iterrows():
        task_name = ev_row['Name']
        for index, ac_row in ac_df.iterrows():
            if task_name != ac_row['Name']:
                continue
            else:
                print(f"{task_name:<40}", end='')

                for week in weeks:
                    cv_value = ev_row[week] - ac_row[week]
                    print(f"{cv_value:<10}", end='')
                print()
    print()