import pandas as pd

df = pd.read_csv("data/20_2.csv", encoding="utf-8-sig")

print("食物種類數：", df["整合編號"].nunique())
print("含量的型態：", df["每100克含量"].dtype)

basic = df[df["分析項分類"] == "一般成分"]
print(basic["分析項"].value_counts())

rice = basic[basic["樣品名稱"].str.contains("白飯", na=False)]
print(rice[["樣品名稱", "分析項", "含量單位", "每100克含量"]].to_string(index=False))