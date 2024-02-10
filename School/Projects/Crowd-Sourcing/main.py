# Imports
from CrowdSourcing import CrowdSourcing

from decimal import DivisionByZero
import time
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import mplcursors
import numpy as np
from flask import Flask


if __name__ == "__main__":
    cs = CrowdSourcing()
    cs.main()