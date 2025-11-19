import params, analysis
from progress.bar import Bar
import numpy as np
from numpy import pi, arctan
from numpy.random import normal, uniform

def H(x, y):
    return x * (y > params.eps)

def beta(x):
    return params.bm - 2. / pi * (params.bm - params.b0) * arctan(x / params.g)

N = int(params.T / params.dt)
N_avg = int(params.tau / params.dt)

#Signal averages
S0 = uniform(size = params.n)
S0 /= np.sqrt(np.square(S0).sum())
S0 *= params.S
#Simulation arrays
S = np.repeat(S0[np.newaxis, :], N, axis = 0) + normal(scale = params.sigma_s * np.sqrt(params.dt), size = (N, params.n))
M = np.zeros((N, params.n))
G = np.zeros((N, params.n, params.n))
Gavg = np.zeros((params.n, params.n))

def simStep(i, S, M, G, Gavg):
    dM = - params.gamma * M[i] + S[i] - params.omega * H(G[i].sum(axis = -1), M[i])
    Mmat = np.tile(M[i], [M[i].size, 1])
    Mmat += np.transpose(Mmat)
    if i >= N_avg - 1:
        dG = - beta(Gavg / N_avg) * G[i] + params.alpha * Mmat
    else:
        dG = - beta(params.g) * G[i] + params.alpha * Mmat

    M[i + 1] = M[i] + dM * params.dt + normal(scale = params.sigma_m * np.sqrt(params.dt), size = params.n)
    G[i + 1] = G[i] + dG * params.dt + normal(scale = params.sigma_g * np.sqrt(params.dt), size = params.n)
    G[i + 1] = (G[i + 1] + np.transpose(G[i + 1])) / 2.
    if i >= N_avg - 1:
        Gavg -= G[i - N_avg + 1]
    Gavg += G[i + 1]

bar = Bar("Running simulations", max = N - 1)
for i in range(0, N - 1):
    bar.next()
    simStep(i, S, M, G, Gavg)
bar.finish()

#analysis.displayData(M)
analysis.displayAutoCorr(M)
