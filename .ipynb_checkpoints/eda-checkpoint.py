import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv('train.csv')
df.head(10)
# sns.boxplot(df["Sex"],df["Age"])
sns.barplot(df['Pclass'])
plt.show()
# sns.scatterplot(data = df , x = 'total_bill',y = 'tip', hue = 'sex',style = 'smoker')
# plt.show()
# male = df[df["sex"]=="Male"]

# female = df[df["sex"]=="Female"]


# color = ['red','yellow','magenta','green']


# plt.bar(x_bar_color,y,width = 0.5,color = color)
# plt.show()

# print(male)

# sns.barplot(data = df,y = 'total_bill',x = 'day',hue = 'sex')
# plt.show()

# sns.boxplot(data = df,y= 'total_bill',x = 'sex',)
# plt.show()
# df['sex']=df['sex'].map({'Male': 1,'Female':0})

# sns.distplot(df['sex'],df['tip'])

# x_label = df[""]












# x = df['day'].unique()

# print(x)
# y =df.groupby('day')['total_bill'].sum()

# z = df.groupby('day')['tip'].sum()
# width = 0.3
# x1 = [i+width for i in range(len(x))]
# plt.bar(x,y,width = 0.3,color = 'r',align = 'center',edgecolor = 'k',label = 'total_bill')
# plt.bar(x1,z,width = 0.3,color = 'y',align = 'center',edgecolor = 'k',label = 'tips')
# plt.xlabel('total_bill,tips')
# plt.ylabel('total')
# plt.title('bill and tips graph')
# plt.show()
