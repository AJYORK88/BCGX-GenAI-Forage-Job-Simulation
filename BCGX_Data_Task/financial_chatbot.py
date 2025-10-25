import pandas as pd
import re

# Load the analyzed financial data
data_path = 'C:/Users/ajyor/OneDrive/Documents/Coding_Projects/BCGX_Data_Task/financial_data_analyzed.xlsx'
df = pd.read_excel(data_path)

def simple_chatbot(user_query):
    # Normalize query to lowercase for easier matching
    user_query = user_query.lower().strip()

    # Define regex patterns for query parsing
    company_pattern = r'(microsoft|tesla|apple)'
    year_pattern = r'(2022|2023|2024|2025)'

    # Extract company and year from query
    company_match = re.search(company_pattern, user_query)
    year_match = re.search(year_pattern, user_query)

    company = company_match.group(0).title() if company_match else None
    year = int(year_match.group(0)) if year_match else None

    # Handle missing company or year
    if not company or not year:
        return "Please specify a valid company (Microsoft, Tesla, Apple) and year (2022-2025)."

    # Filter DataFrame for the company and year
    row = df[(df['Company'] == company) & (df['Year'] == year)]
    if row.empty:
        return f"No data found for {company} in {year}."

    # Query handlers
    if "total revenue" in user_query:
        revenue = row['Total Revenue'].iloc[0]
        return f"The total revenue for {company} in {year} is ${revenue:,.0f} million."

    elif "net income changed" in user_query:
        prev_year = year - 1
        row = df[(df['Company'] == company) & (df['Year'] == year)]
        if row.empty:
            return f"No data found for {company} in {year}."
        growth = row['Net Income Growth (%)'].iloc[0]
        if pd.isna(growth):
            return f"No net income growth data available for {company} in {year} (first year in dataset)."
        direction = "increased" if growth > 0 else "decreased"
        return f"The net income for {company} {direction} by {abs(growth):.2f}% from {prev_year} to {year}."

    elif "total assets" in user_query:
        assets = row['Total Assets'].iloc[0]
        return f"The total assets for {company} in {year} are ${assets:,.0f} million."

    elif "cash flow from operating activities" in user_query:
        cash_flow = row['Cash Flow from Operating Activities'].iloc[0]
        return f"The cash flow from operating activities for {company} in {year} is ${cash_flow:,.0f} million."

    elif "revenue growth" in user_query:
        growth = row['Revenue Growth (%)'].iloc[0]
        if pd.isna(growth):
            return f"No revenue growth data available for {company} in {year} (first year in dataset)."
        direction = "increased" if growth > 0 else "decreased"
        return f"The revenue for {company} {direction} by {abs(growth):.2f}% from {year-1} to {year}."

    else:
        return "Sorry, I can only respond to predefined queries about total revenue, net income change, total assets, cash flow, or revenue growth."

# Command-line interaction
print("Welcome to the Financial Chatbot! Type 'exit' to quit.")
while True:
    user_query = input("Enter your query (e.g., 'What is the total revenue for Microsoft in 2025?'): ")
    if user_query.lower() == 'exit':
        print("Goodbye!")
        break
    response = simple_chatbot(user_query)
    print(response)
