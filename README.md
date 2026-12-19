# econ5200-final-project

# State EV Incentives and EV Adoption

This project examines whether state EV purchase incentives are associated with the share of registered light-duty vehicles that are electric. It uses state-level data from 2016–2024 and a difference-in-differences model.

The estimated increase is 0.605 percentage points, but the result is provisional because policy records are incomplete and the assumptions needed for a causal interpretation are uncertain.

- [Interactive dashboard](https://econ5200-final-project-app.streamlit.app/) 
- [Video presentation](https://youtu.be/6ymIw66mfvw )

## Reproduce the analysis

1. Clone the repository and open a terminal in the project folder.
2. Install the analysis dependencies:

   ```bash
   pip install jupyter numpy pandas matplotlib statsmodels linearmodels openpyxl
   ```

3. Open `final_project_starter.ipynb` and run the cells in order. The source files must remain in the `data` folder. Running the notebook may regenerate the panel and dashboard files.

To run the dashboard locally:

```bash
pip install -r requirements.txt
streamlit run app.py
```
