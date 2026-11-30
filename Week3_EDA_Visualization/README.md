Week 3 -- Exploratory Data Analysis (EDA) and Visualization
Project Overview
This project performs exploratory data analysis on the cleaned Hotel
Booking Demand dataset prepared during Week 2 of the Hospitality Data
Analysis project.

The purpose is to explore hotel booking patterns, cancellation
behaviour, room-rate distribution, monthly booking trends, relationships
between numerical variables, and potential outliers using Python.
Dataset
- Input file: hotel_bookings_cleaned.csv
- Records: 87,396
- Columns: 32
- Source within this project: Cleaned output produced by the Week
  2 Python Data Pipeline.
The dataset inspection found missing values in the following columns:

  Column       Missing values
children                  4
country                 452
agent                12,193
company              82,137

These missing values are reported by the analysis; this Week 3 script
does not impute them.
Tools and Libraries
- Python
- pandas
- Matplotlib
- Seaborn
- os (Python standard library)
Install the required libraries:
pip install pandas matplotlib seaborn
Project Structure
Week3_EDA_Visualization/
|
+-- eda_analysis.py
+-- hotel_bookings_cleaned.csv
+-- statistical_summary.csv
+-- correlation_results.csv
+-- charts/
|   +-- hotel_type.png
|   +-- cancellation.png
|   +-- adr_distribution.png
|   +-- monthly_trend.png
|   +-- lead_time_adr.png
|   +-- correlation_heatmap.png
+-- README.md
+-- Week3_EDA_Report.docx

The charts folder and the two CSV summary files are generated when the
Python script runs. The Word report is the project report prepared for
the Week 3 submission.
How to Run the Project
1. Open the Week3_EDA_Visualization folder in VS Code.
2. Make sure hotel_bookings_cleaned.csv is in the same folder as
   eda_analysis.py.
3. Open the VS Code terminal in this folder.
4. Install the libraries if they are not already installed:
   pip install pandas matplotlib seaborn
5. Run the script:
   python eda_analysis.py

After successful execution, the terminal displays the dataset
information, missing-value counts, descriptive statistics, ADR
correlations, and IQR outlier results. The script prints
EDA Analysis Completed Successfully! when it reaches the end.
Analysis Performed
1. Dataset inspection: Checked dataset shape, first records, column
   data types and missing values.
2. Descriptive statistics: Generated summary statistics for
   numerical columns using describe().
3. Hotel type distribution: Compared the number of City Hotel and
   Resort Hotel records.
4. Cancellation distribution: Compared bookings coded as 0 (not
   cancelled) and 1 (cancelled).
5. ADR distribution: Examined the distribution of Average Daily
   Rate using a histogram.
6. Monthly booking trend: Grouped records by arrival year and month
   and plotted the monthly counts.
7. Lead time versus ADR: Used a scatter plot to explore the
   relationship between booking lead time and ADR.
8. Correlation analysis: Calculated correlations among numerical
   columns and visualized them with a heatmap.
9. Outlier detection: Applied the Interquartile Range (IQR) rule to
   ADR.

Key Findings
The following findings are based on the executed analysis and chart
observations:
- The dataset contains 87,396 records and 32 columns.
- The mean ADR is approximately 106.34, the median is 98.10,
  and the standard deviation is approximately 55.01.
- ADR is right-skewed, with most records concentrated in lower price
  ranges. The maximum ADR in the descriptive statistics is 5,400.
- The cancellation variable has a mean of 0.274898, equivalent to
  an approximate cancellation proportion of 27.49%.
- The IQR method produced a lower fence of -21, an upper fence of
  227, and flagged 2,490 potential ADR outliers.
- The correlation between children and ADR is approximately
  0.326, the largest positive ADR correlation among the variables
  shown in the script output. Correlation does not establish
  causation.
- The lead-time-versus-ADR scatter plot did not show a strong linear
  relationship in the visual review.
- The monthly trend chart showed an overall increase in booking volume
  across the displayed period, with seasonal fluctuations.
- The hotel type chart showed a higher number of City Hotel records
  than Resort Hotel records.

Output Files
  File or folder                      Description
  charts/hotel_type.png             Hotel type distribution

  charts/cancellation.png           Booking cancellation distribution

  charts/adr_distribution.png       ADR histogram

  charts/monthly_trend.png          Monthly booking trend

  charts/lead_time_adr.png          Lead time versus ADR scatter plot

  charts/correlation_heatmap.png    Numerical correlation heatmap

  statistical_summary.csv           Descriptive statistics exported
from pandas

  correlation_results.csv           Correlation matrix exported from
pandas
Week3_EDA_Report.docx             Detailed Week 3 project report

Conclusion
This project uses Python-based exploratory data analysis to summarize
hotel booking data and identify patterns related to hotel type,
cancellations, room rates, monthly booking activity, numerical
relationships and potential ADR outliers. The generated charts and CSV
summaries provide supporting outputs for the Week 3 report.

Note: IQR-flagged observations are potential statistical outliers
and are not automatically data errors. Correlations describe
associations and should not be interpreted as causal relationships.

