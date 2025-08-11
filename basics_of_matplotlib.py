#MATPLOT#

import matplotlib.pyplot as plt
plt.plot([2,4,6,4])
plt.ylabel("Numbers")
plt.xlabel("Indices")
plt.title("Myplot")
plt.show()
#######################################################
plt.plot([1,3,5,7],[2,4,6,8])
plt.ylabel("Even")
plt.xlabel("Odd")
plt.grid()
plt.show()
#####################################################
plt.plot([1,2,3,4],[1,4,9,16],'ro') #red 'o' shaped point
plt.grid()
plt.show()
########################################################
import numpy as np
t = np.arange(0.,5.,0.2)
plt.plot(t,t**2,'b--',label='^2')    #blue '--' shaped line
plt.plot(t,t**2.2,'rs',label='^2.2') #red squared line
plt.plot(t,t**2.5,'g^',label='^2.5') #green triangled line
plt.grid()
plt.legend()
plt.show()
######################################################
x=[1,2,3,4]
y=[1,4,9,16]
plt.plot(x,y,linewidth=5.0)  #linewidth parameter works for defining the width of the linewidth
plt.show()
######################################################
x1=[1,2,3,4]
y1=[1,4,9,16]
x2=[1,2,3,4]
y2=[2,4,6,8]
lines = plt.plot(x1,y1,x2,y2)
plt.setp(lines[0],color='r',linewidth=2.0)  #use keyword arguments
plt.setp(lines[1],'color','g','linewidth',2.0)  #matlab style string value pairs
plt.grid()
plt.show()
###################################################
def f(t):
  return np.exp(-t) * np.cos(2*np.pi*t)
t1 = np.arange(0.0,5.0,0.1)
t2 = np.arange(0.0,5.0,0.02)

plt.figure(1)
plt.subplot(211)
plt.grid()
plt.plot(t1,f(t1),'b-')

plt.subplot(212)
plt.plot(t2,np.cos(2*np.pi*t2),'r--')
plt.show()
#################################################
plt.figure(1)
plt.subplot(211)
plt.plot([1,2,3])
plt.subplot(212)
plt.plot([4,5,6])

plt.figure(2)
plt.plot([4,5,6])

plt.figure(1)
plt.subplot(211)
plt.title('Easy as 1,2,3')
plt.show()
##############################################
