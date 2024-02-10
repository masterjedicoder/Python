# Imports
from CrowdSourcing import CrowdSourcing

from decimal import DivisionByZero
import time
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import mplcursors
import numpy as np
from flask import Flask


app = Flask(__name__)

@app.route('/') # type: ignore
def home():
    # Your code here. For example:
    cs = CrowdSourcing()
    result = cs.main()
    return result

if __name__ == '__main__':
    app.run(debug=True)