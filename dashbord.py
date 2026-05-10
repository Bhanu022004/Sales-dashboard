import streamlit as st
import pandas as pd
import plotly.express as px

# Load data
df = pd.read_csv('Sample - Superstore.csv', encoding='latin-1')
st.sidebar.title('Filters')
region = st.sidebar.multiselect(
    'Select Region',
    options = df['Region'].unique(),
    default = df['Region'].unique()
)
df = df[df['Region'].isin(region)]


category = st.sidebar.multiselect(
    'Select Category' ,
    options = df['Category'].unique(),
    default = df['Category'].unique()
)

df = df[df['Category'].isin(category)]

st.sidebar.subheader('Date Range')
df['Order Date'] = pd.to_datetime(df['Order Date'])
start_date = st.sidebar.date_input('Start Date', df['Order Date'].min())
end_date = st.sidebar.date_input('End Date', df['Order Date'].max())
df = df[(df['Order Date'] >= pd.Timestamp(start_date)) &
        (df['Order Date'] <= pd.Timestamp(end_date))]


# Dashboard title
st.title('Sales Analysis Dashboard')
st.write('Analyzing $2.3M in sales data to find business insights')

# KPI metrics row
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric('Total Sales', f"${df['Sales'].sum():,.0f}")

with col2:
    st.metric('Total Profit', f"${df['Profit'].sum():,.0f}")

with col3:
    st.metric('Total Orders', df['Order ID'].nunique())

with col4:
    st.metric('Profit Margin', f"{(df['Profit'].sum()/df['Sales'].sum()*100):.2f}%")

# key insight
st.subheader('Key Insights')
col1,col2 = st.columns(2)

with col1:
    st.info('Texas has 37% average discount compared to 7% in California - causing negative profits')

with col2:
    st.warning(' Tables sub-category is losing $17,725 despit high sales volume - review pricing strategy ')


st.subheader('Sales by Category')
category_sales = df.groupby('Category')['Sales'].sum().reset_index()
fig1 = px.bar(category_sales,
              x = 'Category',
              y = 'Sales',
              color = 'Category',
              title = 'Total Sales by Category')
st.plotly_chart(fig1)

# profit by sub category
st.subheader('Profit by Sub-Category')
subcategory_profit = df.groupby('Sub-Category')['Profit'].sum().reset_index()
fig2 = px.bar(subcategory_profit,
              x = 'Sub-Category',
              y = 'Profit',
              color = 'Profit',
              color_continuous_scale = ['red' , 'yellow', 'green'],
              title = 'Profit by Sub-Category')
st.plotly_chart(fig2)


# Sales by Region

st.subheader('Sales by Region')
region_sales = df.groupby('Region')['Sales'].sum().reset_index()
fig3 = px.pie(region_sales,
              names = 'Region',
              values = 'Sales',
              title = 'Sales by Region')
st.plotly_chart(fig3)

# monthly sales trend

st.subheader('Monthly Sales Trend')
df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Month'] = df['Order Date'].dt.to_period('M').astype(str)
monthly_sales = df.groupby('Month')['Sales'].sum().reset_index()
fig4 = px.line(monthly_sales,
               x = 'Month',
               y = 'Sales',
               title = 'Monthly Sales Trend')
st.plotly_chart(fig4)

# top 10 profitable products 
st.subheader('top 10 most Profitable Products')
top_products = df.groupby('Product Name')['Profit'].sum().reset_index()
top_products = top_products.sort_values('Profit',ascending=False).head(10)
top_products['Profit'] = top_products['Profit'].apply(lambda x: f"s{x:,.2f}")
st.dataframe(top_products,use_container_width=True)

# download filtered data 

st.subheader('Download filtered data')
st.download_button(
    label = 'Download Data as CSV',
    data = df.to_csv(index=False),
    file_name = 'filtered_sales_data.csv',
    mime = 'text/csv'
)