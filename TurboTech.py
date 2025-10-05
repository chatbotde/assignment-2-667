import pandas as pd
import os

# Get the directory of this file
current_dir = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(current_dir, "Turbotech.csv")

# Read the CSV file
turbtch = pd.read_csv(csv_path)

def params(alt):
    alt1 = int(alt/1000)
    alt2 = alt/1000 - alt1
    max_pow = turbtch['Max Power'][alt1] + (turbtch['Max Power'][alt1+1] - turbtch['Max Power'][alt1])*alt2
    sfc = turbtch['TSFC'][alt1] + (turbtch['TSFC'][alt1+1] - turbtch['TSFC'][alt1])*alt2
    return max_pow, sfc