import matplotlib.pyplot as plt
import numpy as np

x=np.random.normal(loc=70,scale=10,size=100)

plt.hist(x)
plt.show()


import matplotlib.pyplot as plt
import numpy as np

x=np.random.normal(loc=70,scale=10,size=100)
x=np.clip(x,0,85)

plt.hist(x,bins=10,edgecolor='black')
plt.show()

plt.title("TEST SCORE")
plt.xlabel("MARKS")
plt.ylabel("STUDENTS")

plt.hist(x,bins=10,edgecolor='black')
plt.show()







#"CORRELATION":-relationship between two variables
#"POSITIVE CORRELATION":-eg; v1 increases,v2 also increases
#"NEGATIVE CORRELATION":-eg:v1 increases,v2 decreases

