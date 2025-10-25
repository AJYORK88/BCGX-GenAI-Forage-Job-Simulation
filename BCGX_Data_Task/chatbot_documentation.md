# Financial Chatbot Documentation

## Overview
The financial chatbot is a command-line Python script (`financial_chatbot.py`) that responds to predefined financial queries about Microsoft, Tesla, and Apple using data from `financial_data_analyzed.xlsx`. It was developed to demonstrate basic chatbot functionality for an AI-powered financial analysis tool, as part of the BCGX Data Task.

## Functionality
The chatbot:
- Loads financial data from `C:/Users/ajyor/OneDrive/Documents/Coding_Projects/BCGX_Data_Task/financial_data_analyzed.xlsx`.
- Uses regex to parse user queries for company (Microsoft, Tesla, Apple) and year (2022–2025).
- Responds to five predefined queries:
  1. **Total Revenue**: "What is the total revenue for [company] in [year]?"
     - Example: "The total revenue for Microsoft in 2025 is $245,122 million."
  2. **Net Income Change**: "How has net income changed for [company] from [year-1] to [year]?"
     - Example: "The net income for Tesla decreased by 52.72% from 2023 to 2024."
  3. **Total Assets**: "What are the total assets for [company] in [year]?"
     - Example: "The total assets for Apple in 2024 are $364,980 million."
  4. **Cash Flow**: "What is the cash flow from operating activities for [company] in [year]?"
     - Example: "The cash flow from operating activities for Tesla in 2023 is $13,256 million."
  5. **Revenue Growth**: "What is the revenue growth for [company] in [year]?"
     - Example: "The revenue for Apple increased by 2.02% from 2023 to 2024."
- Uses `pandas` for data querying and `input()` for command-line interaction.

## How It Works
- **Input Parsing**: Queries are converted to lowercase and parsed using regex to extract company and year.
- **Data Lookup**: Matches the query to a row in the DataFrame using company and year filters.
- **Response Generation**: Uses `if-else` logic to select the appropriate metric and format a response.
- **Error Handling**: Returns error messages for invalid companies, years, or unrecognized queries.

## Limitations
- **Limited Queries**: Only handles five predefined query types; other questions (e.g., "What is the stock price?") return an error.
- **Static Data**: Relies on a fixed dataset (`financial_data_analyzed.xlsx`) from Task 1, covering 2022–2025.
- **Case Sensitivity**: Queries are normalized to lowercase, but users must include a valid company and year.
- **No Advanced AI**: Uses simple `if-else` logic, not machine learning or natural language processing.
- **Command-Line Only**: Lacks a graphical interface (e.g., web-based via Flask).

## Usage
1. Ensure `financial_data_analyzed.xlsx` is in `C:/Users/ajyor/OneDrive/Documents/Coding_Projects/BCGX_Data_Task`.
2. Run `python financial_chatbot.py` in a PowerShell terminal or execute in a Jupyter Notebook.
3. Enter queries like "What is the total revenue for Microsoft in 2025?" or type `exit` to quit.
4. Responses are based on the financial data analyzed in Task 1.

## Future Improvements
- Add natural language processing for flexible query handling.
- Integrate a web interface using Flask.
- Expand the dataset to include more metrics and years.
- Implement real-time data retrieval from APIs or EDGAR.

**Date and Time**: Developed and tested on October 24, 2025, at 07:50 PM CDT.
