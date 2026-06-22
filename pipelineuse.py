import pandas as pd 
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("student_placement_career_success_dataset_2026.csv")

# print(df.head())
# print(df.info())
# plt.xlabel("counts")
# plt.ylabel("Gender")


# x = df["CGPA"]
# y = df["Salary_LPA"]
# plt.bar(y,x,label = "CGPA" ,width = 0.5)
# plt.bar(y,df["DSA_Problems_Solved"],label = "Communication_Skills",width = 0.5)
# plt.bar(y,df["AI_ML_Skill_Level"],label = "AI_ML_Skill_Level",color  = "Yellow",width = 0.5)
# plt.bar(y,df["LeetCode_Rating"],label = "LeetCode_Rating",color = "red",width = 0.5)
# # plt.plot(y,)
# # plt.plot(y,)
# plt.show()

# a = df.describe()
# print(a)

# b = df.corr()
# print(b)
df["Specialization"]=df["Specialization"].apply(lambda x : 1 if x in ["AI/ML" , "Computer Science" ,"Electronics" ,"Data Science"] else 0)
# # print(a)
# df["Gender"]=df["Gender"].map({"Male":1,"Female":0 ,"Other" : 2})
# df["College_Tier"] = df["College_Tier"].map({"Tier 1":1,"Tier 2": 2,"Tier 3": 3})


# print(df.corr()["Salary_LPA"])





plt.pie([df["Specialization"]],autopct = "%1.2f%%")

