import pandas as pd 
import numpy as np 
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing  import OrdinalEncoder
from sklearn.preprocessing  import OneHotEncoder
from sklearn.model_selection import train_test_split



import sklearn
print(sklearn.__version__)
df  = pd.read_csv('student_placement_career_success_dataset_2026.csv')

x = df.iloc[:,1:4]
y = df['Salary_LPA']
x_train,x_test,y_train,y_test = train_test_split(x,y,test_size = 0.3,train_size = 0.7)
# print(df['Specialization'].value_counts())
# print(df.isnull().sum())
print(df['Specialization'].value_counts())
trf = ColumnTransformer(transformers = [('tnf1',OrdinalEncoder(categories = [['Tier 3','Tier 2','Tier 1']]),['College_Tier']),
('tnf2',OneHotEncoder(sparse_output = False,drop = 'first'),['Gender','Specialization'])],remainder = 'passthrough')



x_train_transform = trf.fit_transform(x_train)
column_names = trf.get_feature_names_out()
print(column_names)
print(trf.fit_transform(x_train).shape)
print(trf.transform(x_test).shape)
data_frame = pd.DataFrame(x_train_transform,columns = column_names)
print(data_frame.head())