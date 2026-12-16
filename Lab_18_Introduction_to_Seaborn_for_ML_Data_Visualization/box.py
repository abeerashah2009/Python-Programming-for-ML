from common import *
tips = pd.read_csv('tips.csv')
plt.figure(figsize=(8, 6))
sns.boxplot(x='day', y='total_bill', hue='day', data=tips, legend=False)
plt.title('Box plot of Total Bill by Day')
plt.savefig('box.png')
plt.close()
