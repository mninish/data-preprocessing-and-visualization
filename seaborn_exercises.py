
# # Seaborn Graphs with Explanation (Student Performance Dataset)

# pip install seaborn
# python -m pip install seaborn
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv('student_performance_filee.csv')
print(df)
print(df.head())

# Columns:
# Hours_Studied, Attendance, Previous_Score, Sleep_Hours,
# Practice_Test_Score  -> numerical
# Final_Result          -> categorical (0 = Fail, 1 = Pass)


# ## Scatter Plot
# **Explanation:** Shows relationship between two numerical variables.

# In[ ]:


sns.scatterplot(x='Hours_Studied', y='Practice_Test_Score', data=df)
plt.show()
# X-axis → Hours Studied
# Y-axis → Practice Test Score
# Each dot represents one student.
# Helps identify relationships and trends.

# Use Case: Correlation analysis.


# ## Line Plot
# **Explanation:** Shows trends over time or continuous data.

# In[ ]:


sns.lineplot(x='Hours_Studied', y='Practice_Test_Score', data=df)
plt.show()
# Explanation:

# Connects data points with lines (sorted by x, with a confidence band).
# Useful for observing trends.

# Use Case: Sales trend, stock prices.


# ## Bar Plot
# **Explanation:** Compares averages across categories.

# In[ ]:


sns.barplot(x='Final_Result', y='Practice_Test_Score', data=df)
plt.show()
# Explanation:

# Height of bars represents average values.
# Shows comparison between groups (Fail = 0, Pass = 1).

# Use Case: Average salary by department.


# ## Count Plot
# **Explanation:** Counts the frequency of categorical values.

# In[ ]:


sns.countplot(x='Final_Result', data=df)
plt.show()
# Explanation:

# Displays the number of observations in each category.

# Use Case: Number of students in each class.


# ## Histogram
# **Explanation:** Shows the data Distribution.

# In[ ]:


sns.histplot(df['Practice_Test_Score'], bins=10)
plt.show()
# Explanation:

# Divides data into intervals (bins).
# Shows frequency distribution.

# Use Case: Age distribution.


# ## KDE Plot
# **Explanation:** Displays smooth probability distribution.

# In[ ]:


sns.kdeplot(df['Practice_Test_Score'], fill=True)
plt.show()
# Explanation:

# Smooth version of histogram.
# Helps identify peaks.

# Use Case: Distribution analysis.


# ## Box Plot
# **Explanation:** detect Outliers.and spread of data.

# In[ ]:


sns.boxplot(x='Final_Result', y='Practice_Test_Score', data=df)
plt.show()
# Explanation:

# Middle line → Median
# Box → Q1 to Q3
# Whiskers → Range
# Dots → Outliers

# Use Case: Salary analysis


# ## Violin Plot
# **Explanation:** Shows distribution and density.
#                  Density + spread.

# In[ ]:


sns.violinplot(x='Final_Result', y='Practice_Test_Score', data=df)
plt.show()
# Explanation:

# Similar to box plot.
# Width represents data density.

# Use Case: Distribution comparison.


# ## Strip Plot
# **Explanation:** Displays individual observations.

# In[ ]:


sns.stripplot(x='Final_Result', y='Practice_Test_Score', data=df)
plt.show()

# Explanation:

# Every point is shown.
# Useful for small datasets.


# ## Swarm Plot
# **Explanation:** Displays individual observations without overlap.

# In[ ]:


sns.swarmplot(x='Final_Result', y='Practice_Test_Score', data=df)
plt.show()

# Explanation:

# Similar to strip plot.
# Avoids overlapping points.


# ## Pair Plot
# **Explanation:** Shows pairwise relationships among variables.

# In[ ]:


sns.pairplot(df)
plt.show()

# Explanation:

# Scatter plots for every numerical column pair.
# Histograms on the diagonal.

# Use Case: Exploratory Data Analysis (EDA).


# ## Heatmap
# **Explanation:** Displays correlation using colors.

# In[ ]:


corr = df.corr(numeric_only=True)
sns.heatmap(corr, annot=True, cmap='coolwarm')
plt.show()

# Explanation:

# Values range from -1 to +1
# Dark colors indicate stronger correlation.

# Use Case: Feature selection.


# ## Joint Plot
# **Explanation:** Combines scatter plot and histogram. Scatter+hist.

# In[ ]:


sns.jointplot(x='Hours_Studied', y='Practice_Test_Score', data=df)
# Explanation:

# Center → Scatter plot
# Side → Histograms


# ## Reg Plot
# **Explanation:** Scatter plot with regression line

# In[ ]:


sns.regplot(x='Hours_Studied', y='Practice_Test_Score', data=df)
plt.show()

# Explanation:

# Shows trend line.
# Helps identify linear relationships.


# ## LM Plot
# **Explanation:** Regression plot with grouping support.

# In[ ]:


sns.lmplot(x='Hours_Studied', y='Practice_Test_Score', data=df)

# Explanation:

# Similar to regplot()
# Supports grouping using hue.


# ## Cat Plot
# **Explanation:** General categorical plotting function.

# In[ ]:


sns.catplot(x='Final_Result', y='Practice_Test_Score', kind='bar', data=df)

# Explanation:

# Can create:
# Bar
# Box
# Violin
# Strip
# Swarm
# Point plots


# ## Point Plot
# **Explanation:** Compares means across categories.

# In[ ]:


sns.pointplot(x='Final_Result', y='Practice_Test_Score', data=df)
plt.show()

# Explanation:

# Shows average values connected by lines.
# Useful for comparing trends across categories.


# ## ECDF Plot
# **Explanation:** Displays cumulative distribution.

# In[ ]:


sns.ecdfplot(data=df, x='Practice_Test_Score')
plt.show()

# Explanation:

# Shows the proportion of observations below a given value.
# Useful for comparing distributions.


# ## Rug Plot
# **Explanation:** Shows the location of individual data points.

# In[ ]:


sns.rugplot(x='Practice_Test_Score', data=df)
plt.show()
# Explanation:

# Small vertical ticks represent observations.
# Often combined with histograms or KDE plots.


# ## Displot
# **Explanation:** Figure-level function for distribution visualization.

# In[ ]:


sns.displot(data=df, x='Practice_Test_Score', kde=True)
