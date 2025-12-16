import streamlit as st
import pandas as pd
# import numpy as np
import plotly.express as px

# st.write("Got lots of data? Great! Streamlit can show [dataframes](https://docs.streamlit.io/develop/api-reference/data) with hundred thousands of rows, images, sparklines – and even supports editing! ✍️")

# -----------------------------------------------------------------

st.markdown(""" 

    # 🦾 Minerals Analytics Dashboard
    Based on the problem statement, we build a working software application (MVP) that functions as a "Critical Mineral Analytics & Forecasting Dashboard."
    Here we specifically focuses on Copper, Lithium, and Graphite.
    Here is the breakdown of exactly what we this dashboard is:
            
    ## 📺 Visualizations:
    - 📈 Dynamic charts 
    - 📊 showing trade volumes
    - 🪙 values
    - 💹 unit prices
            
    ---
""")


col1, col2, col3 = st.columns(3)
col1.metric("🥉 Copper", "$5.36/kg", "-1.6%")
col2.metric("✏️ Graphite", "$1.89/kg", "-8.5%")
col3.metric("🔋 Lithium", "$8.50/kg", "4.9%")

st.divider()

# Yearly 🥉 Copper ore Production

tab_copper, tab_graphite, tab_lithium = st.tabs(["🥉 Copper", "✏️ Graphite", "🔋 Lithium"])

with tab_copper:
    data = pd.read_csv("copper.csv")
    df = pd.DataFrame(data).get(["Year-Month","Ore Prod (tons)"])
    fig1 = px.line(df, x='Year-Month', y='Ore Prod (tons)', title="Yearly 🥉 Copper ore Production", markers=True)
    st.plotly_chart(fig1)

    # Yearly 🥉 Copper Concrete Production
    df = pd.DataFrame(data).get(["Year-Month","Concrete Prod (ton)"])
    fig2 = px.line(df, x='Year-Month', y='Concrete Prod (ton)', title="Yearly 🥉 Copper Concrete Production ", markers=True)
    st.plotly_chart(fig2)

    # Yearly Copper Concrete Value Over Time
    df = pd.DataFrame(data).get(["Year-Month","Concrete Value (INR)"])
    fig2 = px.line(df, x='Year-Month', y='Concrete Value (INR)', title="Yearly 🥉 Copper Concrete Value ", markers=True)
    st.plotly_chart(fig2)

with tab_graphite:
    data = pd.read_csv("graphite.csv")
    df = pd.DataFrame(data)
    fig2 = px.line(df, x='Year-Month', y='Graphite Prod (ton)', title="Yearly ✏️ Graphite Concrete Value ", markers=True)
    st.plotly_chart(fig2)
    # st.line_chart(df, x="Year-Month")

with tab_lithium:
    data = pd.read_csv("lithium.csv")
    # fig2 = px.line(df, x='Year-Month', y='', title="Yearly ✏️ Graphite Concrete Value ", markers=True)
    df = pd.DataFrame(data)
    st.text("Yearly ✏️ Graphite Concrete Value ")
    st.line_chart(df, x="Year-Month")

# -----------------------------------------------------------------

st.markdown(""" 

    # Filters: 
     - ✅ Allow users to select a mineral (Copper/Lithium/Graphite) 
     - ✅ Time range 
     - ✅ Trade flow (Import/Export).

""")
data_copper = pd.read_csv('copper.csv')
data_graphite = pd.read_csv('graphite.csv')
data_lithium = pd.read_csv('lithium.csv')

tab_copper, tab_graphite, tab_lithium = st.tabs(["🥉 Copper", "✏️ Graphite", "🔋 Lithium"])
tab_copper.dataframe(data_copper)
tab_graphite.dataframe(data_graphite)
tab_lithium.dataframe(data_lithium)

# -----------------------------------------------------------------

