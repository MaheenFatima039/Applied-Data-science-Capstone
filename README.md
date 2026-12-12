Winning Space Race with Data Science 🚀
SpaceX Falcon 9 First-Stage Landing Prediction
Author: Maheen Fatima
Course: IBM Applied Data Science Capstone — Coursera

This capstone explores historical Falcon 9 launch records to understand first-stage landing outcomes and develop binary classification models. It covers the complete data science workflow: data acquisition, cleaning, exploratory analysis, interactive visualization, and predictive modeling.
Project objectives
- Prepare historical Falcon 9 launch data and define the landing target (Class: 1 = success, 0 = unsuccessful).
- Explore relationships among flight number, payload mass, launch site, orbit, and landing outcomes.
- Analyze historical records with SQL.
- Build interactive maps with Folium and a dashboard with Plotly Dash.
- Tune and evaluate logistic regression, support vector machines, decision trees, and k-nearest neighbors.
Repository contents
Component	Files / contents
Data collection	API and Wikipedia web-scraping notebooks; historical CSV data
Data wrangling	Data-cleaning notebook and dataset_part_2.csv
SQL analysis	SQLite EDA notebook
EDA and feature engineering	Data visualization notebook and Part 3 encoded dataset
Geospatial analysis	Folium launch-site location notebook
Interactive dashboard	spacex-dash-app.py, spacex_launch_dash.csv
Predictive analysis	Machine-learning prediction notebook
Final report	Presentation and PDF, if uploaded


Methodology
1. Acquire launch data via REST API and historical Wikipedia HTML; use the IBM historical CSV when live endpoints are unavailable.
2. Filter Falcon 9 records, handle missing payload mass, retain appropriate missing landing-pad values, and construct binary labels.
3. Explore data with Pandas, Matplotlib, Seaborn, and SQLite.
4. Map launch sites and landing outcomes with Folium; compare site and payload selections using Dash callbacks.
5. One-hot encode categorical variables, standardize features, split the data (80% training / 20% test, random state 2), and tune four classifiers using 10-fold GridSearchCV.
6. Compare cross-validation and test accuracy, then examine confusion matrices.
Key findings
- The saved API-derived data contain 90 launch records: 60 successful outcomes and 30 unsuccessful outcomes (66.67%).
- KSC LC-39A achieved the highest success rate in the separate dashboard snapshot: 76.92%, with 10 successful outcomes.
- Historical landing success generally improved with launch experience.
- In a local reproduction using the saved 90 × 80 feature matrix, logistic regression, SVM, and KNN tied at 83.33% test accuracy. SVM achieved the highest mean cross-validation accuracy (84.82%). The seeded decision tree achieved 72.22% test accuracy. The original notebook's results can differ by dataset, package version, or random seed.
- Small sample sizes can inflate apparent success rates; accuracy alone does not capture all errors.
Technologies
Python, Pandas, NumPy, Matplotlib, Seaborn, BeautifulSoup, Requests, SQLite, Folium, Plotly, Dash, Scikit-learn, and Jupyter.
Run the dashboard
Keep spacex-dash-app.py and spacex_launch_dash.csv in the same directory.
python3.11 -m pip install pandas dash
python3.11 spacex-dash-app.py
Open http://127.0.0.1:8050/ locally, or use Skills Network's Launch Application with port 8050. Select a launch site and adjust the payload slider to explore the results.
Reproduce the notebooks
Open the notebooks in their lab order, starting with API data collection and ending with predictive analysis. Follow the notebook's original environment setup. Some notebooks use JupyterLite/Pyodide; standard Jupyter may require adapting the provided download cells. Verify that local CSV names match the notebook paths.
Data sources and limitations
- SpaceX REST API
- Historical Wikipedia launch records
- IBM Skills Network historical capstone datasets and course-provided lab materials.
The live API returned HTTP 522 and automated Wikipedia access returned HTTP 429 during the lab. Historical data were used when required. SQL, Folium, Dash and ML datasets are separate snapshots; their sample counts should not be combined. The SQL reference benchmarks in the presentation require confirmation against the submitted notebook's own outputs. The local ML rerun reproduces the lab scaling order; future work should fit preprocessing only on training folds and use chronological validation.
Acknowledgments
IBM Skills Network and the Coursera Applied Data Science Capstone course for the original labs, datasets, and report template.
