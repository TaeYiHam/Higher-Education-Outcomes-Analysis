# Capstone Proposal
## Understanding College Outcomes: Completion, Cost, and Post-Graduation Earnings

### Proposed by: Tae Yi (Andrew) Ham
### Advisor: Angelica M. Walker
### George Washington University, Data Science Program

## 1. Objective

The goal of this project is to examine which institutional characteristics are most strongly associated with college completion and post-graduation earnings, and whether these relationships differ across different types of U.S. colleges.

For this project, I plan to:

- Collect and organize institution-level higher education data.
- Compare graduation rates and post-graduation earnings across different types of colleges.
- Examine how factors such as college cost, institution type, location, student demographics, selectivity, and financial aid are associated with student outcomes.
- Use statistical analysis and predictive modeling to identify the factors that are most strongly associated with completion and earnings.
- Compare patterns across different groups of institutions.
- Create an interactive dashboard that allows users to explore colleges and major outcome measures.
- Discuss how the results relate to broader questions of college affordability, access, and student outcomes.

The main tools I expect to use are Python, Pandas, scikit-learn, Plotly, and Streamlit. I may also use SQL to organize and query the data.

## 2. Dataset

The main data sources I plan to use are the U.S. Department of Education College Scorecard and the Integrated Postsecondary Education Data System (IPEDS).

College Scorecard provides institution-level information related to areas such as college completion, cost, student debt, and post-college earnings. IPEDS provides additional information about institutions, including tuition, enrollment, admissions, financial aid, graduation rates, and institutional characteristics.

Potential variables for the project include:

- Graduation or completion rates
- Post-graduation earnings
- Tuition and cost of attendance
- Institution type and control
- Geographic location
- Enrollment
- Student demographic characteristics
- Admissions or selectivity measures
- Financial aid information

I will first review the available variables and years before deciding on the final set of variables. If combining College Scorecard and IPEDS becomes unnecessarily complicated, I will use one dataset as the main source and only add variables from the other dataset when they can be matched reliably.

## 3. Rationale

Colleges in the United States differ greatly in cost, student population, institutional characteristics, and outcomes after graduation. Looking only at tuition, graduation rates, or earnings separately may not provide a complete picture of how institutions differ.

This project will examine which institutional characteristics are most strongly associated with college completion and post-graduation earnings. I am also interested in whether these relationships are similar across different types of colleges.

This topic connects data analysis with broader questions about higher education, including affordability, access, and economic outcomes. The interactive dashboard will also make it easier to explore these differences between institutions rather than presenting the results only in a written report.

## 4. Approach

I plan to complete the project in the following steps:

1. Review the data
   - Examine the available College Scorecard and IPEDS variables.
   - Select the years and variables that are most relevant to the research question.
   - Determine whether the two datasets can be combined reliably.

2. Prepare the data
   - Clean missing or inconsistent values.
   - Standardize institution identifiers and variable formats.
   - Merge selected data when appropriate.
   - Create an institution-level dataset for analysis.

3. Exploratory data analysis
   - Examine the distributions of completion rates, earnings, costs, and other major variables.
   - Compare outcomes across different types of institutions.
   - Create initial visualizations and look for possible relationships in the data.

4. Statistical analysis
   - Examine relationships between institutional characteristics and completion or earnings.
   - Use regression-based methods to estimate which variables have stronger associations with the outcomes.
   - Compare results across different groups of colleges when appropriate.

5. Predictive modeling
   - Test one or more models for predicting an outcome such as completion rate or post-graduation earnings.
   - Compare model performance.
   - Examine which variables are most useful in the models.
   - Keep the focus on interpretable results rather than overly complicated models.

6. Interactive dashboard
   - Build a dashboard that allows users to explore college outcomes.
   - Include filters such as institution type, location, cost, completion rate, and earnings when the data allows.
   - Include visualizations that summarize the main findings from the analysis.

7. Interpretation
   - Summarize the strongest patterns found in the data.
   - Discuss how the results may relate to affordability, access, and student outcomes.
   - Avoid treating statistical associations as proof of causation.

8. Final documentation
   - Document the data preparation, analysis, modeling, limitations, and findings.
   - Finalize the dashboard and prepare the final presentation.

## 5. Timeline

### Weeks 1–2
- Review College Scorecard and IPEDS documentation.
- Finalize the main research questions.
- Select the variables and years for the project.
- Decide whether both datasets are needed.

### Weeks 3–5
- Download and clean the data.
- Merge selected datasets if needed.
- Handle missing values and inconsistent fields.
- Conduct exploratory data analysis.

### Weeks 6–7
- Conduct statistical analysis.
- Test regression and predictive models.
- Compare model results and important variables.

### Weeks 8–10
- Create visualizations.
- Analyze differences across institution types.
- Begin developing the interactive dashboard.
- Document methods and limitations.

### Weeks 11–12
- Finish the dashboard.
- Refine the statistical analysis and modeling.
- Review and interpret the main results.

### Weeks 13–14
- Complete the final documentation.
- Finalize the dashboard.
- Prepare the presentation and final deliverables.

## 6. Expected Number of Students

1 student

This project is intended for one student. I will focus on a manageable number of variables and outcomes instead of trying to include every variable available in College Scorecard or IPEDS.

## 7. Possible Issues

### Dataset Size and Scope

College Scorecard and IPEDS contain many variables and multiple years of data. Trying to include too much information could make the project too large. I will narrow the analysis to variables that are directly related to completion, earnings, and the main research question.

### Missing Data

Some institutions or variables may have missing information. I will examine how much data is missing before deciding whether to remove observations, limit certain comparisons, or use another approach.

### Combining Data Sources

College Scorecard and IPEDS may have different structures or definitions for some variables. I will use institution identifiers and documentation to check the merge. If combining the datasets creates too many problems, I will use one dataset as the main source.

### Differences Between Institutions

Colleges serve different types of students and have different missions. Comparing institutions directly without considering these differences could be misleading. I will include relevant institutional and student characteristics when making comparisons.

### Causality

This project is designed to identify associations between institutional characteristics and outcomes. A relationship in the data does not necessarily mean that one variable causes another, so I will avoid making causal claims that are not supported by the analysis.

### Project Scope

There are many possible questions that could be studied with higher education data. My main focus will remain on completion and post-graduation earnings, with cost and other institutional characteristics used to help explain or compare those outcomes.
