import sys
import numpy as np
import pandas as pd
import matplotlib
import matplotlib.pyplot as plt

print("Python Version:", sys.version.split()[0])
print("numpy Version:", np.__version__)
print("pandas Version:", pd.__version__)
print("matplotlib :", matplotlib.__version__)
print("25EC01026")
print("Roll No.: 25EC01026")
print("Date of Birth: 02/02/2008")

plt.plot([0, 1, 2, 3], [0, 1, 4, 9], marker="o")
plt.title("If you can see this window, the setup works")
plt.xlabel("Drain Voltage")
plt.ylabel("x squared")
plt.grid(True)
plt.show()