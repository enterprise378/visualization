### Load packages
library(data.table)
library(lubridate)
library(zoo)
library(ggplot2)

### Read-in parking data
parking <- fread("Parking_Tags_Data_2025.csv", skip = 1, sep = ",")

### Calculate total fines per day
fines_per_day <- parking[,
                         .(total_fine = sum(SET_FINE_AMOUNT)),
                         by = DATE_OF_INFRACTION]

# Take 7-day moving average
ma_length <- 7
fines_per_day$total_fine_ma <- rollmean(fines_per_day$total_fine, k = ma_length, fill = NA)

### Convert date column to Date type
fines_per_day$date <- ymd(fines_per_day$DATE_OF_INFRACTION)

### Plot total fines per day
ggplot(fines_per_day, aes(x = date, y = total_fine_ma)) +
  geom_line(color = "blue") +
  labs(
    title = "Total Fines per Day (2025), 7-Day Moving Average",
    x = "Calendar Day",
    y = "Total Fine"
  ) +
  theme_light()
