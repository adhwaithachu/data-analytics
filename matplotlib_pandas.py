import matplotlib.pyplot as plt
import pandas as pd

df=pd.read_csv("orders.csv")
print(df.to_string())

Category_Quantity=df.groupby('Category')['Quantity'].sum()
print(Category_Quantity)

line_style = {"color": "blue", "marker": "o", "linestyle": "--"}

plt.plot(Category_Quantity.index,Category_Quantity.values,**line_style)

plt.title("TOTAL QUANTITY SOLD BY CATEGORY")
plt.xlabel("CATEGORY")
plt.ylabel("TOTAL QUANTITY")


plt.show()

# ⿡ BAR GRAPH: Total Quantity Sold by Category
# ============================================================
# Task: Create a bar graph to show the total quantity sold for each product category.
# Hint:
#   1. Group by 'Category' and sum 'Quantity'
#   2. Use plt.bar() to plot
#   3. Label X-axis, Y-axis, and add a title
# Example:
# category_quantity = df.groupby('Category')['Quantity'].sum()
# plt.bar(category_quantity.index, category_quantity.values)

import matplotlib.pyplot as plt
import pandas as pd

df=pd.read_csv("orders.csv")
print(df.to_string())

Category_Quantity=df.groupby('Category')['Quantity'].sum()
print(Category_Quantity)

plt.barh(Category_Quantity.index, Category_Quantity.values)

plt.title("TOTAL QUANTITY SOLD BY CATEGORY")
plt.xlabel("CATEGORY")
plt.ylabel("TOTAL QUANTITY")

plt.show()

# ⿢ BAR GRAPH: Total Sales by Country
# ============================================================
# Task: Create a bar chart showing total sales for each country.
# Hint:
#   1. Add a 'Sales' column: df['Sales'] = df['Quantity'] * df['Price']
#   2. Group by 'Country' and sum 'Sales'
#   3. Sort values in descending order
#   4. Use plt.bar() to plot
#   5. Display the sales value above each bar

import matplotlib.pyplot as plt
import pandas as pd

df=pd.read_csv("orders.csv")
print(df.to_string())

Category_Quantity=df.groupby('Category')['Quantity'].sum()
print(Category_Quantity)

plt.barh(Category_Quantity.index, Category_Quantity.values)

plt.title("TOTAL QUANTITY SOLD BY CATEGORY")
plt.xlabel("CATEGORY")
plt.ylabel("TOTAL QUANTITY")

plt.show()

# ⿣ LINE GRAPH: Daily Sales Trend
# ============================================================
# Task: Plot a line graph showing total sales per day.
# Hint:
#   1. Convert 'OrderDate' to datetime: df['OrderDate'] = pd.to_datetime(df['OrderDate'])
#   2. Group by 'OrderDate' and sum 'Sales'
#   3. Use plt.plot() with markers and line style
#   4. Label X-axis, Y-axis, and add a title


# ⿤ LINE GRAPH: Category-wise Average Price
# ============================================================
# Task: Draw a line chart showing the average product price per category.
# Hint:
#   1. Group by 'Category' and calculate mean of 'Price'
#   2. Use plt.plot() with markers, colors, and line style
#   3. Label axes and add grid lines

import matplotlib.pyplot as plt
import pandas as pd

df=pd.read_csv("orders.csv")
print(df.to_string())

#Group by 'Category' and calculate mean of 'Price'
avg_price = df.groupby('Category')['Price'].mean()

line_style = {"color": "blue", "marker": "o", "linestyle": "-"}

plt.plot(avg_price.index,avg_price.values,**line_style)

plt.title('Average Product Price per Category')
plt.xlabel('Category')
plt.ylabel('Average Price')
plt.grid(True)
plt.show()

plt.tight_layout()
plt.show()











