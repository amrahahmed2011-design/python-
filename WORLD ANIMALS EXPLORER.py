import seaborn as sns
import matplotlib.pyplot as plt
df = sns.load_dataset("penguins")
#remove the rows
df = df.dropna()
print(df.head())
print(df.info())
print(df.describe())
print("SPECIES: ", df['species'].unique())
print("ISLAND: ", df['island'].unique())

sns.histplot(data= df , x= "body_mass_g", bins = 20, color = "purple")
plt.title("Distribution of Body Mass of Penguins")
plt.xlabel("Body Mass (g)")
plt.ylabel("Count")
plt.show()

sns.kdeplot(data= df , x= "flipper_length_mm", color = "green", fill = True, hue = "species")
plt.title("FLIPPER LENGTH DISTRIBUTION OF PENGUINS")
plt.xlabel("FLIPPER LENGTH (mm)")
plt.show()

sns.histplot(data =df , x = "bill_length_mm", kde = True, color = "coral")
plt.title("BILL LENGTH DISTRIBUTION OF PENGUINS")
plt.xlabel("BILL LENGTH (mm)")
plt.ylabel("Count")
plt.show()

#scatter plot
sns.scatterplot(data = df , x = "bill_length_mm", y = "bill_depth_mm", hue = "species")
plt.title("BILL LENGTH VS BILL DEPTH OF PENGUINS")
plt.xlabel("BILL LENGTH (mm)")
plt.ylabel("BILL DEPTH (mm)")
plt.show()

#heatmap
corr = df.corr(numeric_only=True)
print(corr)
sns.heatmap(corr, annot = True, cmap = "coolwarm")
plt.title("CORRELATION HEATMAP OF PENGUINS DATA")
plt.show()