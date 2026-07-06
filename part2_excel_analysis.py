import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

file_path = 'project/data/project3-data.xlsx'
df = pd.read_excel(file_path)

print("Original Data:")
print(df)
print("\nColumn names:", df.columns.tolist())

df.columns = df.columns.str.strip()

print("\nColumn names after cleaning:", df.columns.tolist())

df.rename(columns={
    'Run time for different data size': 'Data size'
}, inplace=True)

print("\nData after renaming:")
print(df)

os.makedirs('figures', exist_ok=True)

fig, axes = plt.subplots(1, 3, figsize=(15, 5))

df.set_index('Data size')[['Alg.1', 'Alg.2', 'Alg.3']].plot(kind='bar', ax=axes[0])
axes[0].set_title('Bar Chart: Algorithm Performance')
axes[0].set_xlabel('Data Size')
axes[0].set_ylabel('Time (seconds)')
axes[0].legend(title='Algorithms')
axes[0].grid(True, alpha=0.3)
axes[0].tick_params(axis='x', rotation=45)

df.plot(x='Data size', y=['Alg.1', 'Alg.2', 'Alg.3'], marker='o', ax=axes[1])
axes[1].set_title('Line Plot: Performance Trends')
axes[1].set_xlabel('Data Size')
axes[1].set_ylabel('Time (seconds)')
axes[1].legend(title='Algorithms')
axes[1].grid(True, alpha=0.3)

df[['Alg.1', 'Alg.2', 'Alg.3']].boxplot(ax=axes[2])
axes[2].set_title('Box Plot: Time Distribution')
axes[2].set_ylabel('Time (seconds)')
axes[2].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('figures/excel_analysis_plots.png', dpi=300, bbox_inches='tight')
plt.show()

new_data = pd.DataFrame({
    'Data size': ['700KB'],
    'Alg.1': [320],
    'Alg.2': [80],
    'Alg.3': [700]
})

with pd.ExcelWriter(file_path, mode='a', if_sheet_exists='overlay') as writer:
    new_data.to_excel(writer, sheet_name='Sheet1', startrow=len(df)+1, index=False, header=False)

df_updated = pd.read_excel(file_path)

df_updated.columns = df_updated.columns.str.strip()

df_updated.rename(columns={
    'Run time for different data size': 'Data size'
}, inplace=True)

print("UPDATED DATA WITH 700KB:")
print(df_updated)

fig, axes = plt.subplots(1, 3, figsize=(15, 5))

df_updated.set_index('Data size')[['Alg.1', 'Alg.2', 'Alg.3']].plot(kind='bar', ax=axes[0])
axes[0].set_title('Updated Bar Chart (with 700KB)')
axes[0].set_xlabel('Data Size')
axes[0].set_ylabel('Time (seconds)')
axes[0].legend(title='Algorithms')
axes[0].grid(True, alpha=0.3)
axes[0].tick_params(axis='x', rotation=45)

df_updated.plot(x='Data size', y=['Alg.1', 'Alg.2', 'Alg.3'], marker='o', ax=axes[1])
axes[1].set_title('Updated Line Plot (with 700KB)')
axes[1].set_xlabel('Data Size')
axes[1].set_ylabel('Time (seconds)')
axes[1].legend(title='Algorithms')
axes[1].grid(True, alpha=0.3)

df_updated[['Alg.1', 'Alg.2', 'Alg.3']].boxplot(ax=axes[2])
axes[2].set_title('Updated Box Plot (with 700KB)')
axes[2].set_ylabel('Time (seconds)')
axes[2].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('figures/excel_analysis_plots_updated.png', dpi=300, bbox_inches='tight')
plt.show()

mean_alg2 = df_updated['Alg.2'].mean()
print(f"Mean execution time for Algorithm 2: {mean_alg2:.2f} seconds")

with open('results_alg2_mean.txt', 'w') as f:
    f.write(f"Mean execution time for Algorithm 2: {mean_alg2:.2f} seconds\n")
    f.write(f"Data used: {df_updated['Data size'].tolist()}\n")
    f.write(f"Algorithm 2 times: {df_updated['Alg.2'].tolist()}\n")

print("\nResults saved to 'results_alg2_mean.txt'")