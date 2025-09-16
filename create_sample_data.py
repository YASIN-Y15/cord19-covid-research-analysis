import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

# Set number of rows you want
num_rows = 2000

# Create sample data similar to CORD-19 dataset
data = {
    'title': [f'COVID-19 Research Paper {i+1}' for i in range(num_rows)],
    'abstract': [f'This study investigates COVID-19 {random.choice(["transmission", "symptoms", "treatment", "vaccine efficacy", "public health measures"])} in {random.choice(["urban", "rural", "global", "local"])} populations.' for _ in range(num_rows)],
    'publish_time': [(datetime(2020, 1, 1) + timedelta(days=random.randint(0, 800))).strftime('%Y-%m-%d') for _ in range(num_rows)],
    'authors': ['; '.join([f'Researcher{random.randint(1, 50)}' for _ in range(random.randint(1, 4))]) for _ in range(num_rows)],
    'journal': [random.choice(['The Lancet', 'Nature', 'Science', 'JAMA', 'BMJ', 'NEJM', 'PLOS One']) for _ in range(num_rows)],
    'source_x': [random.choice(['PubMed Central', 'WHO Database', 'BioRxiv', 'MedRxiv']) for _ in range(num_rows)]
}

# Create DataFrame
df = pd.DataFrame(data)

# Add some missing values (like real data)
df.loc[df.sample(frac=0.15).index, 'abstract'] = np.nan
df.loc[df.sample(frac=0.1).index, 'journal'] = np.nan

# Save as CSV
df.to_csv('metadata_sample.csv', index=False)
print("Sample data created successfully with 2000 rows!")
print("You can now use this file for your assignment.")