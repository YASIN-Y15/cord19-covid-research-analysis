import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the sample data
print("Loading data...")
df = pd.read_csv('metadata_sample.csv')  # CHANGED FROM 'metadata.csv'

# Basic exploration
print("Dataset shape:", df.shape)
print("\nColumn information:")
print(df.info())
print("\nMissing values per column:")
print(df.isnull().sum())

# Handle missing values
df['abstract'] = df['abstract'].fillna('No abstract available')
df['journal'] = df['journal'].fillna('Unknown journal')

# Convert publish_time to datetime and extract year
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
df['year'] = df['publish_time'].dt.year

# Save cleaned data
df.to_csv('cleaned_metadata.csv', index=False)
print("Cleaned data saved to cleaned_metadata.csv")

# Create visualizations
print("Creating visualizations...")

# Publications per year
plt.figure(figsize=(12, 6))
yearly_counts = df['year'].value_counts().sort_index()
yearly_counts.plot(kind='bar')
plt.title('Number of Research Publications per Year')
plt.xlabel('Year')
plt.ylabel('Number of Publications')
plt.tight_layout()
plt.savefig('publications_per_year.png')
plt.close()

# Top journals
plt.figure(figsize=(12, 6))
top_journals = df['journal'].value_counts().head(10)
top_journals.plot(kind='barh')
plt.title('Top 10 Journals by Number of Publications')
plt.xlabel('Number of Publications')
plt.ylabel('Journal')
plt.tight_layout()
plt.savefig('top_journals.png')
plt.close()

print("Visualizations saved as PNG files")