#Number of odorant types
n = 4
#Self-inhibition rate
gamma = 0.1
#Coupling strength from granular to mitral
omega = 0.1
#Coupling strength from mitral to granular
alpha = 1.
#Granular cell death rate parameters
b0 = 0.01 #min death rate
bm = 0.1 #max death rate
g = 5. #scale
#Granular cell life span
tau = 10.
#Signal strength
S = 10.
#Source noise strength
sigma_s = 0.01
#Mitral cell noise strength
sigma_m = 0.01
#Granular cell noise strength
sigma_g = 0.01
#Time step
dt = 0.001
#Total time
T = 10000
#Numerical threshold for mitral activity, used in the H function
eps = 1e-2