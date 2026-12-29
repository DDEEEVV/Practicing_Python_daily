# Bank market capitalization

[Analysis](study.py) · [Tests](test_study.py) · [Original work](market_cap_challenge_day2.py)

Calculate capitalization weights and rankings from the bank dictionary exercise.

## What the results show

The largest sample entry accounts for 20.58% of the final exercise total. The original exercise and the options and NLP folders remain available for independent study.

## Explore the results

Open `docs/index.html` in a browser after cloning. Choose a metric, filter rows by label and export the displayed data as CSV. The report works offline.

To rebuild the report and run its tests from this directory, use Python 3.10+ with the standard library.

```sh
python3 study.py
python3 -m unittest -v test_study
```

## Method and limits

Load only the literal dictionary via the Python syntax tree. Market capitalizations are historical exercise inputs in billions of USD. Weights use the final dictionary.

**Data source** — Original practice dictionary, including its stated Citi adjustment, American Express addition and Wachovia removal.

## Project history

This analysis extends the original coursework. The tests cover the new analysis and its documented fixtures. Legacy notebooks and integrations may require their original environment.

<details>
<summary>Original project notes and credits</summary>

# Practicing_Python_Daily

## After graduating the FinTech Boot Camp from Rutgers University. I started practicing Python and its main libraries daily, some of the projects I have worked can be found in this repo.

### Certificates earned during this Daily Practice:

>> ![Python Basics](certificates/python_basics_coursera.png)

>> ![Python and Statistics for Financial Analysis](certificates/Python_Statistics_FinancialAnalysis.png)

</details>
