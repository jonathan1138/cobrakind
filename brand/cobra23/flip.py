import numpy as np
M=np.array([[-0.574,1.43,0.144],[0.426,0.43,0.144],[0.426,1.43,-0.856]]); Mi=np.linalg.inv(M)
h2c=lambda h:np.array([int(h[i:i+2],16) for i in (1,3,5)])/255
c2h=lambda c:'#'+''.join(f'{int(round(float(np.clip(v,0,1))*255)):02X}' for v in c)
def pre(h): return c2h(1-Mi@h2c(h))
def shown(h): return c2h(M@(1-h2c(h)))
def mix(h,w,t): return c2h(h2c(h)*(1-t)+h2c(w)*t)
