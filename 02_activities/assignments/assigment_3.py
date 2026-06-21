### Load libraries
import pandas as pd
import matplotlib.pyplot as plt

### Read-in parking ticket data
parking = pd.read_csv("Parking_Tags_Data_2025.csv",
                      skiprows=1,
                      dtype={'TIME_OF_INFRACTION': str},
                      encoding='latin1')

### Calculate total fines by infraction code
fines_by_infraction = (
    parking
    .groupby('INFRACTION_CODE', as_index=False)['SET_FINE_AMOUNT']
    .sum()
    .rename(columns = {'SET_FINE_AMOUNT': 'TOTAL_FINE_AMOUNT'}))

### Plot total fines against infraction code
# Find top N infraction codes by total fine
topN = 20
top_fines = (
    fines_by_infraction
    .sort_values('TOTAL_FINE_AMOUNT', ascending=False)
    .head(topN))

# Convert columns to arrays
total_fines = top_fines['TOTAL_FINE_AMOUNT'].to_numpy()
infraction_codes = top_fines['INFRACTION_CODE'].astype('Int64').astype(str).to_numpy()

# Create figure
fig, ax = plt.subplots(figsize = (9, 3))
ax.bar(infraction_codes, total_fines)
ax.set_title('Total Fines by Infraction Code (Top 20), 2025')
ax.set_xlabel('Infraction Code')
ax.set_ylabel('Total Fines')
