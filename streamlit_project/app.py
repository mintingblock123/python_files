from click import option
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt

set_page_config = st.set_page_config(
    page_title="Startup Funding Analysis",
    page_icon=":bar_chart:",
    layout="wide"
)



df = pd.read_csv('D:\\python_files\\streamlit_project\\cleaned_startup.csv')
df['Date'] = pd.to_datetime(df['Date'], format='mixed', dayfirst=True, errors='coerce')
df['Month'] = df['Date'].dt.month
df['Year'] = df['Date'].dt.year

def overall_analysis():
     st.title('Overall Analysis')
     col1, col2, col3, col4 = st.columns(4)
     #total amount invested in Indian Startups
     total_amount_invested = round(df['Amount'].sum())

     #maximum amount invested in a single startup
     Max_amt_invested = df.groupby('Startup Name')['Amount'].sum().sort_values(ascending=False).head(1).values[0]

     #avg
     avg_amount_invested = df.groupby('Startup Name')['Amount'].sum().mean()

     #total startups funded
     total_startups_funded = df['Startup Name'].nunique()
    

     with col1:
        st.metric("Total Amount Invested: ",str(round(total_amount_invested)), " Cr")
     with col2:
        st.metric("Max Amount Invested: ",str(round(Max_amt_invested)), " Cr")
     with col3:
         st.metric("Average Amount Invested: ",str(round(avg_amount_invested)), " Cr")
     with col4:
        st.metric("Total Startups Funded: ",str(total_startups_funded))

     st.header("MoM Investments")
     selected_option = st.selectbox("Select Type",['Total', 'Count'])
     if selected_option == 'Total':
        temp_df = df.groupby(['Year', 'Month'])['Amount'].sum().reset_index()
        temp_df['x_axis'] = temp_df['Month'].astype('str') + '-' + temp_df['Year'].astype('str')
     else:
        temp_df = df.groupby(['Year', 'Month'])['Amount'].count().reset_index()
        temp_df['x_axis'] = temp_df['Month'].astype('str') + '-' + temp_df['Year'].astype('str')

     fig3, ax = plt.subplots()
     ax.plot(temp_df['x_axis'], temp_df['Amount'])
     st.pyplot(fig3)

def load_investor_details(investors_name):
    st.title(investors_name)
#latest 5 investments
    last_5_investment = df[df['Investors Name'].str.contains(investors_name, na=False)][
        ['Date', 'Startup Name', 'City  Location', 'Investment Type', 'Amount']
    ].head(5)

    st.subheader("Last 5 Investments")
    st.dataframe(last_5_investment)


#5 highest investments
    col1, col2 = st.columns(2)
    with col1:
        series_top5_investments_ = df[df['Investors Name'].str.contains(investors_name, na=False)
                                ].groupby('Startup Name')['Amount'].sum().sort_values(ascending=False).head(5)

        st.subheader("Top 5 Investments")

        fig, ax = plt.subplots()
        ax.bar(series_top5_investments_.index, series_top5_investments_.values)
        st.pyplot(fig)

    with col2:
            series_sectors = df[df['Investors Name'].str.contains(investors_name, na=False)
                                    ].groupby('Industry Type')['Amount'].sum()
    
            st.subheader("sectors invested in")
            fig1, ax = plt.subplots()
            ax.pie(series_sectors, labels=series_sectors.index, autopct='%1.1f%%', startangle=90)
            st.pyplot(fig1)

    df['Date'] = pd.to_datetime(df['Date'], format='mixed', dayfirst=True)
    df['Years'] = df['Date'].dt.year
    series_investments = df[df['Investors Name'].str.contains(investors_name, na=False)
                                ].groupby('Years')['Amount'].sum()
    
    st.subheader("YoY Investments")
    fig2, ax = plt.subplots()
    ax.plot(series_investments.index, series_investments.values)
    st.pyplot(fig2)
        


st.sidebar.title("Startup Funding Analysis")

option = st.sidebar.selectbox('Select startup type',['Overall Analysis', 'Investor', 'StartUp'])
if option == 'Overall Analysis':
         overall_analysis()

elif option == 'Startup':
    st.sidebar.selectbox('Select startup',sorted(df['Startup Name'].unique().tolist()))
    btn1 = st.sidebar.button('Find Startup Details')
    st.title('Startup Details')

else:  
    selected_investor =st.sidebar.selectbox('Select startup',sorted(set(df['Investors Name'].str.split(',').sum())))
    btn2 = st.sidebar.button('Find Investor Details')
    if btn2:
        load_investor_details(selected_investor)
    