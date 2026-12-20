# Name: Aman kumar
# Roll Number: 11751
# Unit: 4
# Question Number: 4.3

from pathlib import Path
import numpy as np
    
rng = np.random.default_rng(11752)
values = rng.integers(100, 1000, 120).astype(float)
sales = values.reshape(30, 4)
sales[2, 1] = -1
sales[9, 3] = np.nan
np.savetxt(Path(__file__).with_name("store_sales.csv"), sales, delimiter=",",
           header="North,South,East,West", comments="", fmt="%.0f")

invalid = ~np.isfinite(sales) | (sales < 0)
medians = np.ma.median(np.ma.masked_where(invalid, sales), axis=0)
sales = np.where(invalid, medians.data, sales)
blocks = sales.reshape(3, 10, 4)
for axis, label in [(1, "Daily"), (0, "By store")]:
    print(label)
    for function in (np.sum, np.mean, np.std, np.argmax):
        print(function.__name__, function(sales, axis=axis).round(2))
print("Second ten-day block:", blocks[1])
print("Week two, South store:", sales[7:14, 1])
print("Above 90th percentile:", sales[sales > np.percentile(sales, 90)])
share = sales / sales.sum(axis=1, keepdims=True) * 100
print("Daily store shares (%):", share.round(2))
