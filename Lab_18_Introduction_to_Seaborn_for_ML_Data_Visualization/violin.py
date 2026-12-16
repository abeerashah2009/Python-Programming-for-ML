from common import *
tips = pd.read_csv('tips.csv')
plt.figure(figsize=(8, 6))
sns.violinplot(x='day', y='total_bill', hue='day', data=tips,
               inner='quartile', legend=False)
plt.title('Violin plot of Total Bill by Day')
plt.savefig('violin.png')
plt.close()
