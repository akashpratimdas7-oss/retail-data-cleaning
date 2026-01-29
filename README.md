## Retail Transaction Data Cleaning

### Problems
Raw Retail Tranasction data from Business System had missing values,duplicate records and inconsistent formatting

### cleaning decision taken
- Standardize column names
- Removed returned or cancelled records(negative quantities)
- Removed duplicate rows
- Removed missing column of CustomerId(because its not useable for analysis)
- Converted invoice date time to proper format

### tools used
- Python
- Pandas

### Result
- Clean and analysis ready dataset.