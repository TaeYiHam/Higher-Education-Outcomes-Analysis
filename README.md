# Understanding College Outcomes: Completion, Cost, and Post-Graduation Earnings

DATS 4001 Data Science Capstone, The George Washington University (Fall 2026)
Tae Yi (Andrew) Ham · Advisor: Angelica M. Walker, PhD

## About this project

Does a more expensive college lead to better outcomes for its students? U.S. colleges differ a lot in cost and in how their students do after college, but most comparisons look at one number at a time. This project examines which school characteristics are related to completion rates and to median earnings ten years after entry, and tests whether Random Forest predicts these outcomes better than linear models.

## Data

The analysis uses the College Scorecard institution-level file from the U.S. Department of Education (`Most-Recent-Cohorts-Institution.csv`, 6,273 institutions and 3,308 variables). After removing schools with missing values, the completion model has 1,618 schools and the earnings model has 1,949. Both samples include only four-year schools.

The raw file is not included in this repository. See `data/README.md` for where to get it.

## Methods

The completion model uses admission rate, annual cost, Pell Grant share, undergraduate enrollment, and institution type. The earnings model uses completion rate, annual cost, Pell Grant share, median debt, and institution type. Linear Regression, Lasso, and Random Forest (1,000 trees, other settings at their defaults) were compared for both outcomes. All three models use the same 80/20 train/test split and the same 10 cross-validation folds (seed 4001).

## Results

Completion model (n = 1,618; test n = 324):

| Model | Test R² | 10-fold CV R² |
| --- | ---: | ---: |
| Linear Regression | 0.4655 | 0.4676 |
| Lasso | 0.4631 | 0.4677 |
| Random Forest | 0.5418 | 0.5298 |

Earnings model (n = 1,949; test n = 390):

| Model | Test R² | 10-fold CV R² |
| --- | ---: | ---: |
| Linear Regression | 0.4967 | 0.4980 |
| Lasso | 0.4962 | 0.4980 |
| Random Forest | 0.5985 | 0.5919 |

Random Forest predicted both outcomes best, with a higher R² than Linear Regression in 9 of 10 folds for completion and 10 of 10 folds for earnings. For completion, cost and Pell Grant share were the most important predictors in both methods. For earnings, completion rate and median debt ranked highest in Random Forest, and the two methods did not agree on cost. Since this is observational data, these results cannot show cause and effect. Expensive schools may simply enroll students who would do well anywhere.

Random Forest results may be slightly different on other R versions.

## Files

- `weekly-updates/`: R Markdown for each weekly update. `Weekly_Update_10.Rmd` is the latest and produces all final numbers above
- `DATS 4001 Capstone.Rmd`: earlier combined analysis (data cleaning, EDA, linear regression, Lasso, PCA)
- `poster/`: poster draft (Weekly Update #9)
- `CollegeValidation.py` and `sql/CollegeValidation.sql`: load the data into SQLite and check that the SQL samples match the R samples
- `validation/`: UNITID lists exported from R (`*_ids.csv`) and the comparison result (`sample_check.csv`)
- `docs/capstone-proposal.md`: project proposal
- `data/README.md`: where to get the data

## How to run

1. Install the R packages: `rmarkdown`, `knitr`, `glmnet`, `randomForest`, `ggplot2`, `scales`
2. Download `Most-Recent-Cohorts-Institution.csv` and put it in the same folder as the Rmd file.
3. Open `weekly-updates/Weekly_Update_10.Rmd` in RStudio and click Knit.

## Sample check (Python + SQLite)

```bash
python3 CollegeValidation.py /path/to/Most-Recent-Cohorts-Institution.csv
```

The data has no duplicate UNITIDs. The R and SQL samples contain exactly the same institutions for all four analyses: 1,618 (completion with admission rate), 2,138 (completion without admission rate), 1,949 (earnings), and 1,727 (PCA).
