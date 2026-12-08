# -*- coding: utf-8 -*-
"""
Run Beethoven reconstruction code 

Author: Francois Lauze, University of Copenhagen
Date: Mon Jan  4 14:11:54 2016
"""


import numpy as np
import ps_utils
import numpy.linalg as la
import matplotlib.pyplot as plt

# read Beethoven data
I, mask, S = ps_utils.read_data_file('Buddha')

print(S.shape)

# get indices of non zero pixels in mask
nz = np.where(mask > 0)
m,n = mask.shape

#Get the image count
img_cnt = S.shape[0]

# for each mask pixel, collect image data
J = np.zeros((img_cnt, len(nz[0])))
for i in range(img_cnt):
    Ii = I[:,:,i]
    J[i,:] = Ii[nz]


# solve for M = rho*N
iS = la.pinv(S)  #chnaged to pinv as inverse on exist for square matricies
#has to make this for each pixel
M = np.dot(iS, J)

# get albedo as norm of M and normalize M
Rho = la.norm(M, axis=0)
N = M/np.tile(Rho, (3,1))

n1 = np.zeros((m,n))
n2 = np.zeros((m,n))
n3 = np.ones((m,n))
n1[nz] = N[0,:]
n2[nz] = N[1,:]
n3[nz] = N[2,:]

_,(ax1,ax2,ax3) = plt.subplots(1,3)
ax1.imshow(n1)
ax2.imshow(n2)
ax3.imshow(n3)
plt.show()

z = ps_utils.unbiased_integrate(n1, n2, n3, mask)
z = np.nan_to_num(z)

ps_utils.display_surface(z)

#### now using ransac
M = np.zeros((3, J.shape[1]))

#### TODO add experimentation with threshold #### at threshold 40 we cant see anythin

for p in range(J.shape[1]):
    I_pixel = J[:, p]

    ransac_res = ps_utils.ransac_3dvector((I_pixel, S), 25)

    if ransac_res is not None:
        M[:, p] = ransac_res[0]




# get albedo as norm of M and normalize M
Rho = la.norm(M, axis=0)
N = M/np.tile(Rho, (3,1))

n1 = np.zeros((m,n))
n2 = np.zeros((m,n))
n3 = np.ones((m,n))
n1[nz] = N[0,:]
n2[nz] = N[1,:]
n3[nz] = N[2,:]

_,(ax1,ax2,ax3) = plt.subplots(1,3)
ax1.imshow(n1)
ax2.imshow(n2)
ax3.imshow(n3)
plt.show()

z = ps_utils.unbiased_integrate(n1, n2, n3, mask)
z = np.nan_to_num(z)

ps_utils.display_surface(z)

#### now using smooth normal fiels

for iter in [100, 200, 500]:

    N1, N2, N3 = ps_utils.smooth_normal_field(n1, n2, n3, mask)

    _,(ax1,ax2,ax3) = plt.subplots(1,3)
    ax1.imshow(N1)
    ax2.imshow(N2)
    ax3.imshow(N3)
    plt.show()

    z = ps_utils.unbiased_integrate(N1, N2, N3, mask)
    z = np.nan_to_num(z)

    ps_utils.display_surface(z)