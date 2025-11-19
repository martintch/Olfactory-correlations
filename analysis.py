import numpy as np
from scipy.signal import correlate
import params
from matplotlib import pyplot as plt

def displayData(data):
    n, m = data.shape

    t = np.linspace(0, (n - 1) * params.dt, n)
    fig, axs = plt.subplots(m, 1, sharex = True)
    for i, ax in enumerate(axs):
        ax.scatter(t, data[:, i])
        ax.grid(True)

    plt.show()

def displayAutoCorr(all_data):

    N_avg = int(params.tau / params.dt)
    data = all_data[all_data.shape[0] // 2::N_avg]
    n, m = data.shape

    fig, axs = plt.subplots(m, 1, sharex = True)

    for i, ax in enumerate(axs):
        ax.acorr(data[:, i], usevlines = True, normed = False, maxlags = n // 2, lw = 2)
        ax.grid(True)

    plt.show()

#def calcAvgCorrLen(all_data):


#def calcSingleCorrLen(i, j, data):
#    n = data.shape[0]

#    x = np.linspace(0, )