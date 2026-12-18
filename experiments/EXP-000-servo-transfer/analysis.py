"""Regenerates results.png from raw_data.csv. Run: python analysis.py"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

HERE = Path(__file__).parent
data = np.genfromtxt(HERE / "raw_data.csv", delimiter=",", names=True)
x, y = data.dtype.names[:2]

# Per experiment: compute the metric of record and its uncertainty here, and print them.

fig, ax = plt.subplots()
ax.plot(data[x], data[y], ".")
ax.set_xlabel(x)
ax.set_ylabel(y)
fig.savefig(HERE / "results.png", dpi=150)
