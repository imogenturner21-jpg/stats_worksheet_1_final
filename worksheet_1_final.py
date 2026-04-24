#!/usr/bin/env python
# coding: utf-8

# In[1]:


directory='/nfs/cfs/home3/zcfa/zcfairt/GEOG0187/'
filename="KC1_NO2_2024.csv"
file_path=directory+filename
file_path


# In[2]:


import os.path
os.path.isfile(file_path)


# In[3]:


# Import relevant packages
import csv
import numpy as np

# Open the file:
with open(file_path, newline='', encoding='utf-8') as f:
    # Read the file:
    reader = csv.reader(f, delimiter=',')
    # Declare variables to extract from file:
    row_names = []
    col_names = []
    KC1_NO2_2024 = []
    # Loop over rows in file:
    for row in reader:
        # Identify row with column names:
        if row[0]=="   Date   ":
            col_names=row
        # Identify rows with row name and data values:
        if row[0][6:]=="2024" or row[0][8:]=="2024":
            # Loop over data items in row:
            for i, rr in enumerate(row[1:]):
                # Find blank cells and change to not-a-number (np.nan):
                if rr=="      ":
                    rr = np.nan
                # Append data to 1D array:
                KC1_NO2_2024.append(np.array(rr))
            # Append first entry to row names:
            row_names.append(row[0])


# In[4]:


len(KC1_NO2_2024)


# In[5]:


type(KC1_NO2_2024)


# In[6]:


KC1_NO2_2024 = np.array(KC1_NO2_2024)
KC1_NO2_2024 = KC1_NO2_2024.astype(float)


# In[7]:


np.nanmin(KC1_NO2_2024)


# In[8]:


np.nanmax(KC1_NO2_2024)


# In[9]:


np.count_nonzero(np.isnan(KC1_NO2_2024))


# In[10]:


percent_missing = np.round((82/8784)*100, 2)
print(percent_missing)


# In[11]:


print(np.nanmean(KC1_NO2_2024))


# In[12]:


print(np.nanstd(KC1_NO2_2024))


# In[13]:


np.nanmedian(KC1_NO2_2024)


# In[14]:


np.nanpercentile(KC1_NO2_2024,[25,75])


# In[15]:


# Import packages needed to plot histogram:
import matplotlib.pyplot as plt
from matplotlib import colors
from matplotlib.ticker import PercentFormatter
# Define plot window:
fig, axs = plt.subplots(1, 1, sharey=True, tight_layout=True)
# Declare number of bins:
n_bins = 25
# Plot the histogram:
axs.hist(KC1_NO2_2024, bins=n_bins)
# Add axes labels:
axs.set_title("KC1 NO₂ Concentrations 2024")
axs.set_ylabel('frequency of observations')
axs.set_xlabel('NO2 [ug/m3]')
# Identify location of mean:
axs.vlines(x=np.nanmean(KC1_NO2_2024), ymin=0, ymax=1150, colors='k', linestyles='--', label="Mean")
# Identify location of median:
axs.vlines(x=np.nanmedian(KC1_NO2_2024), ymin=0, ymax=1150, colors='r', linestyles='--', label="Median")
axs.legend()


# In[16]:


directory='/nfs/cfs/home3/zcfa/zcfairt/GEOG0187/'
filename="MY1_NO2_2024.csv"
file_path=directory+filename
file_path


# In[17]:


import os.path
os.path.isfile(file_path)


# In[18]:


# Import relevant packages
import csv
import numpy as np

# Open the file:
with open(file_path, newline='', encoding='utf-8') as f:
    # Read the file:
    reader = csv.reader(f, delimiter=',')
    # Declare variables to extract from file:
    row_names = []
    col_names = []
    MY1_NO2_2024 = []
    # Loop over rows in file:
    for row in reader:
        # Identify row with column names:
        if row[0]=="   Date   ":
            col_names=row
        # Identify rows with row name and data values:
        if row[0][6:]=="2024" or row[0][8:]=="2024":
            # Loop over data items in row:
            for i, rr in enumerate(row[1:]):
                # Find blank cells and change to not-a-number (np.nan):
                if rr=="      ":
                    rr = np.nan
                # Append data to 1D array:
                MY1_NO2_2024.append(np.array(rr))
            # Append first entry to row names:
            row_names.append(row[0])


# In[19]:


len(MY1_NO2_2024)


# In[20]:


type(MY1_NO2_2024)


# In[21]:


MY1_NO2_2024 = np.array(MY1_NO2_2024)
MY1_NO2_2024 = MY1_NO2_2024.astype(float)


# In[22]:


np.nanmin(MY1_NO2_2024)


# In[23]:


np.nanmax(MY1_NO2_2024)


# In[24]:


np.count_nonzero(np.isnan(MY1_NO2_2024))


# In[25]:


percent_missing = np.round((430/8784)*100, 2)
print(percent_missing)


# In[26]:


print(np.nanmean(MY1_NO2_2024))


# In[27]:


print(np.nanstd(MY1_NO2_2024))


# In[28]:


np.nanmedian(MY1_NO2_2024)


# In[29]:


np.nanpercentile(MY1_NO2_2024,[25,75])


# In[30]:


# Import packages needed to plot histogram:
import matplotlib.pyplot as plt
from matplotlib import colors
from matplotlib.ticker import PercentFormatter
# Define plot window:
fig, axs = plt.subplots(1, 1, sharey=True, tight_layout=True)
# Declare number of bins:
n_bins = 25
# Plot the histogram:
axs.hist(MY1_NO2_2024, bins=n_bins)
# Add axes labels:
axs.set_title("MY1 NO₂ Concentrations 2024")
axs.set_ylabel('Frequency')
axs.set_xlabel('NO2 [ug/m3]')
# Identify location of mean:
axs.vlines(x=np.nanmean(MY1_NO2_2024), ymin=0, ymax=1150, colors='k', linestyles='--', label="Mean")
# Identify location of median:
axs.vlines(x=np.nanmedian(MY1_NO2_2024), ymin=0, ymax=1150, colors='r', linestyles='--', label="Median")
axs.legend()

