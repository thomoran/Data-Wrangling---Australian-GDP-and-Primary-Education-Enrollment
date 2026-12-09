# Data-Wrangling---Australian-GDP-and-Primary-Education-Enrollment

Combine primary education data with the messy GDP data from the link provided below:
https://www.kaggle.com/datasets/gradymoran/gdp-per-capita-messy 

# Australia GDP and Primary Education Enrollment – Data Wrangling Project

## Project Overview

This project focused on cleaning, transforming, and combining two separate datasets to examine the relationship between Australia's GDP per capita and primary education enrollment from 2001 to 2020.

The original datasets contained international education enrollment information and GDP per capita data. Using Python, I extracted the relevant information for Australia, cleaned and reshaped the datasets, and combined them into a single structured dataset.

The final dataset was exported to a CSV file and imported into a SQLite database for storage and querying.

## Project Objectives

- Extract Australia's primary education enrollment data for 2001–2020.
- Obtain Australia's GDP per capita data for the same period.
- Clean and transform both datasets into a consistent format.
- Merge the datasets using the year column.
- Export the cleaned dataset to CSV.
- Store the resulting data in a SQLite database.
- Visualize the relationship between GDP per capita and primary education enrollment.

## Tools and Technologies

- **Python:** Data cleaning, transformation, and analysis.
- **Pandas:** Data manipulation, filtering, reshaping, and merging.
- **Matplotlib:** Data visualization and scatterplot creation.
- **SQLite:** Database creation and data storage.
- **Jupyter Notebook:** Development and execution of the project.

## Data Wrangling Process

The project involved several data preparation steps:

1. **Data Acquisition:** Imported the United Nations education dataset and a separate GDP per capita dataset.
2. **Data Filtering:** Selected Australia from both datasets and extracted the relevant indicators.
3. **Data Cleaning:** Removed unnecessary columns and rows, corrected headers, and addressed formatting inconsistencies.
4. **Data Transformation:** Used Pandas `melt()` and transpose operations to reshape the datasets into a consistent structure.
5. **Data Type Conversion:** Converted the year columns to integer values to ensure compatibility when merging.
6. **Data Integration:** Combined the education and GDP datasets using the year column.
7. **Data Export:** Exported the final dataset to CSV and inserted the data into a SQLite database.
8. **Database Validation:** Queried the SQLite database to verify that the data was successfully inserted.

## Results and Findings

The final dataset contains 20 years of data (2001–2020) with three columns:

| Column | Description |
|---|---|
| Year | Calendar year of the observation |
| Primary Enrollment | Primary education enrollment in Australia |
| GDP | GDP per capita in current US dollars |

The analysis showed that Australia's GDP per capita increased considerably over the study period. Primary education enrollment also increased overall, although the relationship was not consistently linear.

A scatterplot was created using Matplotlib to visualize the relationship between the two variables. The results suggested a somewhat positive relationship, although additional statistical analysis would be needed to establish the strength and significance of that relationship.

## Repository Contents

The repository includes the project deliverables:

- **Education_gdp.csv:** Cleaned dataset containing Australia's primary education enrollment and GDP per capita from 2001–2020.
- **SQLite Database:** Database containing the finalized dataset in a SQL table.
- **data_description.json:** Documentation describing the dataset columns, data types, and definitions.
- **Final report.docx:** Paper discussing the purpose of the project, challenges, and overall findings.
- **API_SE.PRM.ENRL_DS2_en_csv_v2_4538564-1.zip:** Uncleaned primary education enrollment data. Combine with GDP data provided in the Kaggle link at the top. 

## Skills Demonstrated

- Data wrangling and preprocessing
- Data cleaning and transformation
- Handling inconsistent CSV formatting
- Data reshaping with Pandas
- Combining datasets using merge operations
- Exploratory data visualization
- Python programming
- SQL database creation and querying
- Data validation and documentation

## Conclusion

This project provided practical experience working with multiple datasets and transforming unstructured information into a clean, usable format. It demonstrated the importance of data preparation before analysis and provided hands-on experience with Python, Pandas, Matplotlib, and SQLite.

The completed project demonstrates an end-to-end data wrangling workflow, from acquiring and cleaning raw data to integrating, visualizing, exporting, and storing the final dataset.
