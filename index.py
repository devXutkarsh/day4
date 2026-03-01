# sliding window technique

import numpy as np

arr= np.array([3,8,2,5,7,6,12])
w=4
current=0
maxx= 0
for i in range(0,w):
  current += arr[i]
  
maxx=current
for i in range(1,len(arr)-w+1):
  current= current- arr[i-1]+arr[i+w-1]
  # print(current)
  if(current>maxx):
    maxx=current
print(maxx)



