import pandas as pd 
import matplotlib.pyplot as plt 
import seaborn as sns 
import numpy as np
from sklearn.preprocessing import OrdinalEncoder

df  = pd.read_csv('customers.csv')

# print(df.iloc[:,2:])

from sklearn.model_selection import train_test_split

#  from sklearn.preprocessing import StandardScaler

x_train , x_test ,y_train ,y_test = train_test_split(df.iloc[:,0:2],df.iloc[:,-1],test_size = 0.2)
print(x_train)
print(y_train)
# a = x_train.shape,x_test.shape
# print(a)

# scaler  = StandardScaler()

# scaler.fit(x_train)

# x_train_scaled = scaler.transform(x_train)
# x_test_scaled = scaler.transform(x_test)



# x_train_scaled = pd.DataFrame(x_train_scaled,columns = x_train.columns)

# x_test_scaled = pd.DataFrame(x_test_scaled ,columns = x_test.columns)

# print(np.round(x_train_scaled.describe(),1))

# fig,(ax1,ax2) = plt.subplots(ncols = 2,figsize = (12,5))

# ax1.scatter(x_train['Age'],x_train['EstimatedSalary'],color = 'blue')
# ax1.set_title('before scaling')



# ax2.scatter(x_train_scaled["Age"],x_train_scaled['EstimatedSalary'],color = 'red')

# ax2.set_title("after scaling")
# plt.show()


# fig,(ax1,ax2) = plt.subplots(ncols = 2,figsize = (12,5))

# ax1.set_title('before scaling')
# sns.kdeplot(x_train['Age'],ax = ax1)
# sns.kdeplot(x_train['EstimatedSalary'],ax = ax1)

# ax2.set_title("after scaling")
# sns.kdeplot(x_train_scaled['Age'],ax = ax2)
# sns.kdeplot (x_train_scaled['EstimatedSalary'],ax=ax2)
# plt.show()



