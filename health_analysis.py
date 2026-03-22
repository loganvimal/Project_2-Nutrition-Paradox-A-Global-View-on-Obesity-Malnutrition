import streamlit as st
import pandas as pd
import pymysql

# DB Connection
def get_connection():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="loganWolf@123",
        database="nutrition_analysis"
    )

def run_query(query):
    conn = get_connection()
    df = pd.read_sql(query, conn)
    conn.close()
    return df

#  Page Configuration
st.set_page_config(page_title="Global Nutrition Dashboard", layout="wide")
st.title("\U0001F30D Global Obesity & Malnutrition Analytics (2012–2022)")

section = st.sidebar.selectbox(
    "Select Analysis Section",
    ["Obesity Analysis", "Malnutrition Analysis", "Combined Analysis"]
)

# OBESITY QUERIES
if section == "Obesity Analysis":

    query_option = st.sidebar.selectbox("Select Query", [
        "1\uFE0F\u20E3 Top 5 Regions (2022)",
        "2\uFE0F\u20E3 Top 5 Countries Highest Obesity",
        "3\uFE0F\u20E3 Obesity Trend - India",
        "4\uFE0F\u20E3 Average Obesity by Gender",
        "5\uFE0F\u20E3 Country Count by Level & Age Group",
        "6\uFE0F\u20E3 CI Width Reliability",
        "7\uFE0F\u20E3 Average by Age Group",
        "8\uFE0F\u20E3 Consistent Low Obesity Countries",
        "9\uFE0F\u20E3 Female vs Male Gap",
        "\U0001F51F Global Average Per Year"
    ])
    st.subheader("\U0001F4C4 Data")
    #st.dataframe(df, use_container_width=True)
    

    if query_option == "1\uFE0F\u20E3 Top 5 Regions (2022)":
        query = """
        SELECT Region, AVG(Mean_Estimate) avg_obesity
        FROM obesity
        WHERE Year = 2022
        GROUP BY Region
        ORDER BY avg_obesity DESC
        LIMIT 5
        """
        df=run_query(query)
        st.dataframe(df)
        st.subheader("\U0001F4C8 Visualization")
        st.bar_chart(df.set_index("Region"))
        
    elif query_option == "2\uFE0F\u20E3 Top 5 Countries Highest Obesity":
        query = """
        SELECT Country, AVG(Mean_Estimate) avg_obesity
        FROM obesity
        GROUP BY Country
        ORDER BY avg_obesity DESC
        LIMIT 5
        """
        df = run_query(query)
        st.dataframe(df)
        st.bar_chart(df.set_index("Country"))

    elif query_option == "3\uFE0F\u20E3 Obesity Trend - India":
        query = """
        SELECT Year, AVG(Mean_Estimate) avg_obesity
        FROM obesity
        WHERE Country='India'
        GROUP BY Year
        ORDER BY Year
        """
        df = run_query(query)
        st.dataframe(df)
        st.line_chart(df.set_index("Year"))

    elif query_option == "4\uFE0F\u20E3 Average Obesity by Gender":
        query = """
        SELECT Gender, AVG(Mean_Estimate) avg_obesity
        FROM obesity
        GROUP BY Gender
        """
        df = run_query(query)
        st.dataframe(df)
        st.bar_chart(run_query(query).set_index("Gender"))

    elif query_option == "5\uFE0F\u20E3 Country Count by Level & Age Group":
        query = """
        SELECT Age_Group, Obesity_Level, COUNT(DISTINCT Country) country_count
        FROM obesity
        GROUP BY Age_Group, Obesity_Level
        """
        df = run_query(query)
        st.dataframe(df)
        pivot_df = df.pivot(index="Age_Group", columns="Obesity_Level", values="country_count")
        st.bar_chart(pivot_df)

    elif query_option == "6\uFE0F\u20E3 CI Width Reliability":
        query = """
        SELECT Country, AVG(CI_Width) avg_ci
        FROM obesity
        GROUP BY Country
        ORDER BY avg_ci DESC
        LIMIT 5
        """
        df1 = run_query(query)
        st.write("Least Reliable")
        st.dataframe(df1)
        st.bar_chart(df1.set_index("Country"))

        query2 = """
        SELECT Country, AVG(CI_Width) avg_ci
        FROM obesity
        GROUP BY Country
        ORDER BY avg_ci ASC
        LIMIT 5
        """
        df2 = run_query(query2)
        st.write("Most Consistent")
        st.dataframe(df2)
        st.bar_chart(df2.set_index("Country"))

    elif query_option == "7\uFE0F\u20E3 Average by Age Group":
        query = """
        SELECT Age_Group, AVG(Mean_Estimate) avg_obesity
        FROM obesity
        GROUP BY Age_Group
        """
        df = run_query(query)
        st.dataframe(df)
        st.bar_chart(df.set_index("Age_Group"))

    elif query_option == "8\uFE0F\u20E3 Consistent Low Obesity Countries":
        query = """
        SELECT Country, AVG(Mean_Estimate) avg_obesity, AVG(CI_Width) avg_ci
        FROM obesity
        GROUP BY Country
        HAVING avg_obesity < 25 AND avg_ci < 5
        ORDER BY avg_obesity ASC
        LIMIT 10
        """
        df = run_query(query)
        st.dataframe(df)
        st.bar_chart(df.set_index("Country")[["avg_obesity"]])

    elif query_option == "9\uFE0F\u20E3 Female vs Male Gap":
        query = """
        SELECT o1.Country, o1.Year,
               (o1.Mean_Estimate - o2.Mean_Estimate) AS female_male_gap
        FROM obesity o1
        JOIN obesity o2
        ON o1.Country = o2.Country AND o1.Year = o2.Year
        WHERE o1.Gender='Female' AND o2.Gender='Male'
        ORDER BY female_male_gap DESC
        LIMIT 10
        """
        df = run_query(query)
        st.dataframe(df)
        st.bar_chart(df.set_index("Country")[["female_male_gap"]])

    elif query_option == "\U0001F51F Global Average Per Year":
        query = """
        SELECT Year, AVG(Mean_Estimate) global_avg
        FROM obesity
        GROUP BY Year
        ORDER BY Year
        """
        df = run_query(query)
        st.dataframe(df)
        st.line_chart(df.set_index("Year"))

# MALNUTRITION QUERIES

elif section == "Malnutrition Analysis":

    query_option = st.sidebar.selectbox("Select Query", [
        "1\uFE0F\u20E3 Avg by Age Group",
        "2\uFE0F\u20E3 Top 5 Countries Highest",
        "3\uFE0F\u20E3 Africa Trend",
        "4\uFE0F\u20E3 Gender Average",
        "5\uFE0F\u20E3 CI Width by Level",
        "6\uFE0F\u20E3 Yearly Change (India/Nigeria/Brazil)",
        "7\uFE0F\u20E3 Lowest Regions",
        "8\uFE0F\u20E3 Increasing Malnutrition",
        "9\uFE0F\u20E3 Min/Max Year-wise",
        "\U0001F51F High CI Flags"
    ])

    st.subheader("\U0001F4C4 Data")

    if query_option == "1\uFE0F\u20E3 Avg by Age Group":
        query = """
        SELECT Age_Group, AVG(Mean_Estimate) avg_malnutrition
        FROM malnutrition
        GROUP BY Age_Group
        """
        df = run_query(query)
        st.dataframe(df)
        st.subheader("\U0001F4C8 Visualization")
        st.bar_chart(df.set_index("Age_Group"))

    elif query_option == "2\uFE0F\u20E3 Top 5 Countries Highest":
        query = """
        SELECT Country, AVG(Mean_Estimate) avg_malnutrition
        FROM malnutrition
        GROUP BY Country
        ORDER BY avg_malnutrition DESC
        LIMIT 5
        """
        df = run_query(query)
        st.dataframe(df)
        st.subheader("\U0001F4C8 Visualization")
        st.bar_chart(df.set_index("Country"))

    elif query_option == "3\uFE0F\u20E3 Africa Trend":
        query = """
        SELECT Year, AVG(Mean_Estimate) avg_malnutrition
        FROM malnutrition
        WHERE Region='Africa'
        GROUP BY Year
        ORDER BY Year
        """
        df = run_query(query)
        st.dataframe(df)
        st.subheader("\U0001F4C8 Visualization")
        st.line_chart(df.set_index("Year"))

    elif query_option == "4\uFE0F\u20E3 Gender Average":
        query = """
        SELECT Gender, AVG(Mean_Estimate) avg_malnutrition
        FROM malnutrition
        GROUP BY Gender
        """
        df = run_query(query)
        st.dataframe(df)
        st.subheader("\U0001F4C8 Visualization")
        st.bar_chart(df.set_index("Gender"))

    elif query_option == "5\uFE0F\u20E3 CI Width by Level":
        query = """
        SELECT Age_Group, AVG(CI_Width) avg_ci
        FROM malnutrition
        GROUP BY Age_Group
        """
        df = run_query(query)
        st.dataframe(df)
        st.subheader("\U0001F4C8 Visualization")
        st.bar_chart(df.set_index("Age_Group"))

    elif query_option == "6\uFE0F\u20E3 Yearly Change (India/Nigeria/Brazil)":
        query = """
        SELECT Country, Year, AVG(Mean_Estimate) avg_malnutrition
        FROM malnutrition
        WHERE Country IN ('India','Nigeria','Brazil')
        GROUP BY Country, Year
        ORDER BY Country, Year
        """
        df = run_query(query)
        st.dataframe(df)

        st.subheader("\U0001F4C8 Visualization")

        # Pivot for multi-line chart
        pivot_df = df.pivot(index="Year", columns="Country", values="avg_malnutrition")
        st.line_chart(pivot_df)

    elif query_option == "7\uFE0F\u20E3 Lowest Regions":
        query = """
        SELECT Region, AVG(Mean_Estimate) avg_malnutrition
        FROM malnutrition
        GROUP BY Region
        ORDER BY avg_malnutrition ASC
        LIMIT 5
        """
        df = run_query(query)
        st.dataframe(df)
        st.subheader("\U0001F4C8 Visualization")
        st.bar_chart(df.set_index("Region"))

    elif query_option == "8\uFE0F\u20E3 Increasing Malnutrition":
        query = """
        SELECT Country,
               MIN(Mean_Estimate) AS earliest,
               MAX(Mean_Estimate) AS recent,
               (MAX(Mean_Estimate) - MIN(Mean_Estimate)) AS increase_value
        FROM malnutrition
        GROUP BY Country
        HAVING increase_value > 0
        ORDER BY increase_value DESC
        """
        df = run_query(query)
        st.dataframe(df)
        st.subheader("\U0001F4C8 Visualization")
        st.bar_chart(df.set_index("Country")[["increase_value"]])

    elif query_option == "9\uFE0F\u20E3 Min/Max Year-wise":
        query = """
        SELECT Year,
               MIN(Mean_Estimate) min_value,
               MAX(Mean_Estimate) max_value
        FROM malnutrition
        GROUP BY Year
        """
        df = run_query(query)
        st.dataframe(df)
        st.subheader("\U0001F4C8 Visualization")
        st.line_chart(df.set_index("Year"))

    elif query_option == "\U0001F51F High CI Flags":
        query = """
        SELECT Country, Year, CI_Width
        FROM malnutrition
        WHERE CI_Width > 5
        ORDER BY CI_Width DESC
        """
        df = run_query(query)
        st.dataframe(df)
        st.subheader("\U0001F4C8 Visualization")
        st.bar_chart(df.set_index("Country")[["CI_Width"]])

# COMBINED QUERIES

elif section == "Combined Analysis":

    query_option = st.sidebar.selectbox("Select Query", [
        "1\uFE0F\u20E3 Obesity vs Malnutrition (5 Countries)",
        "2\uFE0F\u20E3 Gender Disparity Comparison",
        "3\uFE0F\u20E3 Region Avg (Africa vs Americas)",
        "4\uFE0F\u20E3 Obesity Up & Malnutrition Down",
        "5\uFE0F\u20E3 Age-wise Trend"
    ])

    st.subheader("\U0001F4C4 Data")

    if query_option == "1\uFE0F\u20E3 Obesity vs Malnutrition (5 Countries)":
        query = """
        SELECT o.Country,
               AVG(o.Mean_Estimate) obesity_avg,
               AVG(m.Mean_Estimate) malnutrition_avg
        FROM obesity o
        JOIN malnutrition m
        ON o.Country=m.Country AND o.Year=m.Year
        GROUP BY o.Country
        LIMIT 5
        """
        df = run_query(query)
        st.dataframe(df)
        st.subheader("\U0001F4C8 Visualization")
        st.bar_chart(df.set_index("Country"))

    elif query_option == "2\uFE0F\u20E3 Gender Disparity Comparison":
        query = """
        SELECT o.Gender,
               AVG(o.Mean_Estimate) obesity_avg,
               AVG(m.Mean_Estimate) malnutrition_avg
        FROM obesity o
        JOIN malnutrition m
        ON o.Country=m.Country AND o.Year=m.Year AND o.Gender=m.Gender
        GROUP BY o.Gender
        """
        df = run_query(query)
        st.dataframe(df)
        st.subheader("\U0001F4C8 Visualization")
        st.bar_chart(df.set_index("Gender"))

    elif query_option == "3\uFE0F\u20E3 Region Avg (Africa vs Americas)":
        query = """
        SELECT o.Region,
               AVG(o.Mean_Estimate) obesity_avg,
               AVG(m.Mean_Estimate) malnutrition_avg
        FROM obesity o
        JOIN malnutrition m
        ON o.Country=m.Country AND o.Year=m.Year
        WHERE o.Region IN ('Africa','Americas Region')
        GROUP BY o.Region
        """
        df = run_query(query)
        st.dataframe(df)
        st.subheader("\U0001F4C8 Visualization")
        st.bar_chart(df.set_index("Region"))

    elif query_option == "4\uFE0F\u20E3 Obesity Up & Malnutrition Down":
        query = """
        SELECT o.Country
        FROM obesity o
        JOIN malnutrition m
        ON o.Country=m.Country
        GROUP BY o.Country
        HAVING MAX(o.Mean_Estimate) > MIN(o.Mean_Estimate)
           AND MAX(m.Mean_Estimate) < MIN(m.Mean_Estimate)
        """
        df = run_query(query)
        st.dataframe(df)


    elif query_option == "5\uFE0F\u20E3 Age-wise Trend":
        query = """
        SELECT o.Age_Group,
               AVG(o.Mean_Estimate) obesity_avg,
               AVG(m.Mean_Estimate) malnutrition_avg
        FROM obesity o
        JOIN malnutrition m
        ON o.Country=m.Country AND o.Year=m.Year
        GROUP BY o.Age_Group
        """
        df = run_query(query)
        st.dataframe(df)
        st.subheader("\U0001F4C8 Visualization")
        st.bar_chart(df.set_index("Age_Group"))