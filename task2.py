import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("titanic.csv")

df.head()

df.info()

df.describe()



# Check missing values
df.isnull().sum()

sns.countplot(x="Survived", data=df)
plt.title("Survival Distribution of Passengers")
plt.xlabel("Survived (0 = No, 1 = Yes)")
plt.ylabel("Number of Passengers")
plt.show()


survival_rate = df["Survived"].value_counts(normalize=True) * 100
survival_rate.plot(kind="bar")
plt.title("Survival Percentage")
plt.ylabel("Percentage")
plt.show()
