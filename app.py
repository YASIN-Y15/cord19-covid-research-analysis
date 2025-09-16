import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Set page configuration
st.set_page_config(
    page_title="CORD-19 Research Analysis",
    page_icon=":microscope:",
    layout="wide"
)

# Title
st.title("COVID-19 Research Publications Analysis")
st.markdown("Exploring the CORD-19 dataset of COVID-19 research papers")

# Load data
@st.cache_data
def load_data():
    return pd.read_csv('cleaned_metadata.csv')

df = load_data()

# Sidebar filters
st.sidebar.header("Filters")
year_range = st.sidebar.slider(
    "Select Year Range",
    min_value=int(df['year'].min()),
    max_value=int(df['year'].max()),
    value=(int(df['year'].min()), int(df['year'].max()))
)

# Filter data based on selection
filtered_df = df[(df['year'] >= year_range[0]) & (df['year'] <= year_range[1])]

# Main content
col1, col2, col3 = st.columns(3)
col1.metric("Total Publications", df.shape[0])
col2.metric("Years Covered", f"{int(df['year'].min())} - {int(df['year'].max())}")
col3.metric("Unique Journals", df['journal'].nunique())

# Tabs for different views
tab1, tab2, tab3 = st.tabs(["Overview", "Publications by Year", "Top Journals"])

with tab1:
    st.header("Dataset Overview")
    st.dataframe(filtered_df.head(10))
    
    st.subheader("Missing Values Overview")
    missing_data = filtered_df.isnull().sum()
    st.bar_chart(missing_data)

with tab2:
    st.header("Publications by Year")
    yearly_counts = filtered_df['year'].value_counts().sort_index()
    st.bar_chart(yearly_counts)
    
    # Show data table
    st.subheader("Yearly Publication Counts")
    st.write(yearly_counts.reset_index().rename(columns={'index': 'Year', 'year': 'Count'}))

with tab3:
    st.header("Top Journals")
    top_journals = filtered_df['journal'].value_counts().head(10)
    st.bar_chart(top_journals)
    
    # Show data table
    st.subheader("Top 10 Journals")
    st.write(top_journals.reset_index().rename(columns={'index': 'Journal', 'journal': 'Count'}))

# Search functionality
st.sidebar.header("Search Publications")
search_term = st.sidebar.text_input("Enter search term")
if search_term:
    search_results = filtered_df[filtered_df['title'].str.contains(search_term, case=False, na=False)]
    st.sidebar.write(f"Found {len(search_results)} publications")
    for _, row in search_results.head(5).iterrows():
        st.sidebar.write(f"- {row['title']} ({row['year']})")

# Footer
st.markdown("---")
st.markdown("CORD-19 Dataset Analysis | Created with Streamlit")