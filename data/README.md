# Data

`kaggle_survey_2018_multiple_choice_responses.csv.gz` is a gzip-compressed, **unmodified** copy of the multiple-choice responses file from:

> Kaggle. *2018 Kaggle Machine Learning & Data Science Survey*. https://www.kaggle.com/datasets/kaggle/kaggle-survey-2018

- **License:** [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). This is the license field reported by Kaggle's public dataset API for `kaggle/kaggle-survey-2018` (checked 2026-11-23). It is redistributed here under the same license, with attribution. The only change is gzip compression.
- **Integrity:** `SHA256SUMS` lists the checksum of the uncompressed CSV. `python analysis.py` verifies it before running.
- **Shape:** 1 header row (question codes), 1 row of question text, and 23,859 respondent rows.
- The code in this repository is MIT-licensed (see `../LICENSE`). Derived tables in `outputs/` are adaptations of the dataset and are shared under CC BY-SA 4.0.
