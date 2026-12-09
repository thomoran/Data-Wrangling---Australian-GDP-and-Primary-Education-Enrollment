#!/usr/bin/env python
# coding: utf-8

# In[1]:


#Cleaning UN data for Australia only
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import warnings
warnings.filterwarnings('ignore')
df1 = pd.read_csv("D://Data Analytics//Python//data/API_SE.PRM.ENRL_DS2_en_csv_v2_4538564.csv", header=2)   #skipping first couple rows as they are not
                                                                                                            #column indicators/names


# In[2]:


df1.head(20)


# In[3]:


df2=df1.drop(['Country Code', 'Indicator Name', 'Indicator Code'],axis=1)  #dropping unneeded columns


# In[4]:


df2.head() 


# In[5]:


primary_enrollment_aus = df2[df2['Country Name']=='Australia']  #creating new dataframe with just australia rows


# In[6]:


primary_enrollment_aus.head()


# In[7]:


df3 = primary_enrollment_aus.melt(id_vars='Country Name', var_name = 'Year').sort_values('Year')  #another version of the transpose function to 
                                                                                                  #switch the individual years columns into one column
                                                                                                  #with individual years as rows


# In[8]:


#sorting dataframe by ascending year and finding the tail to get relevant years we want

sorted_df3 = df3.sort_values(by="Year") 
sorted_df3.tail(23)


# In[9]:


#creating new dataframe with just those rows since we want years 2001-2020
df_enrollment=sorted_df3.iloc[[i for i in range(41,61)]]
df_enrollment


# In[10]:


#resetting the tables index to be in order
df_enrollment.reset_index(inplace=True,drop=True)
df_primary_enroll = df_enrollment.drop(['Country Name'],axis=1)  #dropping the country name column

df_primary = df_primary_enroll.rename(columns={'value': 'Primary Enrollment'}) #renaming 'values' column to 'Primary Enrollment'



# In[11]:


df_primary['Year']=df_primary['Year'].apply(int)  #making sure year column is of type int in order to merge with second dataframe
df_primary


# In[12]:


df5 = pd.read_csv("D://Data Analytics//Python//data/WDIData.csv")  #reading in gdp data
aus_df = df5[df5['Country Name']=='Australia']  #filtering to only be australia info as this is a really large file
aus_df


# In[13]:


df7=aus_df[aus_df['Indicator Name']== 'GDP per capita (current US$)'].T    #looking at the indicator name column in the file in notepad
                                                                           #we find the value we want is "GDP Per capita (current US$)
                                                                            #we also want to tranpose to properly format for easy reading
df7.head(10)


# In[14]:


df7.reset_index(inplace=True)  #resetting table index
df7.head(10)


# In[15]:


df7.drop([0,1,2,3],inplace=True)   #dropping first four rows since we don't need them
df7.reset_index(inplace=True,drop=True) 
df7.head(10)


# In[16]:


df7.columns=['Year','GDP']  #renaming columns appropriately
df7.head(10)


# In[17]:


df7.tail(22)  #using the tail function to find the years we want


# In[18]:


df_gdp=df7.iloc[[i for i in range(41,61)]]  #creating new dataframe of 2001 to 2020
df_gdp


# In[19]:


df_gdp.reset_index(inplace=True, drop=True)
df_gdp


# In[20]:


df_gdp['Year']=df_gdp['Year'].apply(int)  #changing year column to type int to merge with other dataframe


# In[21]:


primary_enrollment_with_gdp=df_primary.merge(df_gdp,on='Year')   #merging the two dataframes on the year column
primary_enrollment_with_gdp


# In[22]:


#Plotting the data using matplotlib libaray functions
plt.figure(figsize=(8,5))
plt.title("Australia's GDP per capita vs primary education" " enrollment", fontsize=16)
plt.scatter(primary_enrollment_with_gdp["GDP"],primary_enrollment_with_gdp["Primary Enrollment"],edgecolor='k',color='orange',s=200)
plt.xlabel("GDP per capita (US$)", fontsize=15)
plt.ylabel("Primary enrollment (thousands)", fontsize=15)
plt.xticks(fontsize=14)
plt.grid(True)
plt.show()


# In[23]:


import csv
primary_enrollment_with_gdp.to_csv("D://Data Analytics//Python//data/Education_gdp.csv")


# In[24]:


#importing sqlite library and connecting to new database, then creating a new table
import sqlite3
df_csv = pd.read_csv("D://Data Analytics//Python//data/Education_gdp.csv", index_col=0)
conn = sqlite3.connect("D://Data Analytics//Python//data/Education_GDP.db")
df_csv.to_sql("gdp_primary_ed", con=conn)
#ran the cell twice so error of duplicate table returns.


# In[ ]:


#verifying successful table creating in the database
cursor = conn.cursor()
rows = cursor.execute("SELECT * FROM gdp_primary_ed;")
for row in rows:
    print(row)


# In[ ]:




