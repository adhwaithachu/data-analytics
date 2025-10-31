import matplotlib.pyplot as plt

import numpy as np

fruits = np.array(['Apple','Banana','Cherries','dates'])
sales = np.array([400,500,600,450])

line_style = dict(fonsize=15,
                  family='Arial',
                 fontweight='Bold',
                  color='Black')

plt.bar(fruits,sales,color='Red')
plt.title('Fruitsale',fontsize=20,color='Black')
plt.plot(fruits,sales)
plt.show()

import matplotlib.pyplot as plt

import numpy as np

x=np.array([35,25,15,4])
mylabels=["apple","banana","watermelon","dates"]


plt.pie(x,labels=mylabels,
        autopct="%1.1f%%",
        explode=[0,0,0,0.3],
        shadow=True,
        startangle=180
        )

plt.title("fruit sales")
plt.show()


import matplotlib.pyplot as plt

import numpy as np
x1=np.array([0,3,4,5,6,7,8,9,4])
y1=np.array([10,20,50,65,75,78,82,94,98])

plt.title("TEST SCORE")
plt.xlabel("HOURS STUDIED")
plt.ylabel("MARKS")

plt.scatter(x1,y1,color='blue',
            s=50,
            label='CLASS A')

plt.legend()
plt.show()


#STANDARD DEVIATION = spread or deviation from mean value(average)

