import pandas as pd

data = {
    "id": [1,2,3,4,5,6,7,8,3],
    "name": ["Asha","Ravi","John","Meena","Kiran","Ravi","Pooja","Arun","John"],
    "age": [21,22,None,21,23,22,None,24,None],
    "marks": [85,90,78,"abc",88,90,95,70,78],
    "city": ["Mysore","Bangalore","Mangalore","Delhi","Chennai","Bangalore","Mysore","Hyderabad","Mangalore"]
}

df = pd.DataFrame(data)

df.to_csv("Students.csv", index=False)
print("Students.csv created successfully")
print('\n')
df = pd.read_csv("Students.csv")
print(df)
print('\n')
print(df.describe(include="all"))
print(df["age"])
df["marks"] = pd.to_numeric(df["marks"], errors="coerce")
print('\n')
mean_marks = df["marks"].mean()
df["marks"] = df["marks"].fillna(mean_marks)


print(df)

print('\n')
median_age = df["age"].median()
df["age"] = df["age"].fillna(median_age)
print(df)
print('\n')

df.drop_duplicates(inplace=True)
print(df)
print('\n')
print(df.head(5))
print('\n')

print(df.tail(5))
print('\n')
print(df.sample(3))
print('\n')
df = df[df["marks"].notnull()]
print(df)
print('\n')
df.to_csv("Students_Cleaned.csv", index=False)
print("Cleaned CSV saved successfully")

