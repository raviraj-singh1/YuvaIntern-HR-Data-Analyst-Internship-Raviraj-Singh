# YuvaIntern Internship — Raviraj Singh

**Intern:** Raviraj Singh  
**Organization:** YuvaIntern  
**Week 01 report date:** 08/12/2026

This is the single GitHub repository for my internship at **YuvaIntern**. It will hold the assignments I complete during this internship, organized by week.

The repository currently contains the completed/prepared structure for **Week 01: HR Data Collection & Preparation**. Future weekly assignments will be added as separate folders in this same repository. This does not represent multiple internships.

## Repository structure

```text
YuvaIntern-Internship-Raviraj-Singh/
├── README.md
├── INTERNSHIP_TRACKER.md
├── WEEKLY_SUBMISSION_TEMPLATE.md
├── PROJECT_INDEX.md
├── .gitignore
├── Week_01_HR_Data_Collection_Preparation/
│   ├── data/
│   ├── code/
│   ├── documentation/
│   └── Week1_HR_Data_Preparation_Report.docx
├── Week_02_[Task_Name]/       # add when Week 02 task is assigned
├── Week_03_[Task_Name]/       # add when Week 03 task is assigned
└── Week_04_[Task_Name]/       # add when Week 04 task is assigned
```

## Weekly assignments

| Week | Assignment | Status |
|---|---|---|
| 01 | HR Data Collection & Preparation | Prepared; review and submit |
| 02 | To be added when assigned | Not started |
| 03 | To be added when assigned | Not started |
| 04 | To be added when assigned | Not started |

Only Week 01 is included as a prepared assignment. The later week folders above are examples of how to extend this repository; they are not completed tasks.

## Add a new weekly task

When a new assignment is given:
1. Create a folder at the repository root, for example `Week_02_Descriptive_Analysis`.
2. Add subfolders as needed: `data/`, `code/`, `outputs/`, and `documentation/`.
3. Save the source data separately from cleaned or generated outputs.
4. Add the Python script or notebook used to complete the task.
5. Add a report explaining the objective, methodology, code, results and limitations.
6. Update `INTERNSHIP_TRACKER.md`, `PROJECT_INDEX.md` and this README.
7. Commit the new week's work to this same GitHub repository.

## Week 01 project

Week 01 is an HR Data Collection & Preparation exercise. It uses a **synthetic educational dataset**, not real employee records or YuvaIntern employee data. The raw CSV contains 1,512 rows, including 12 deliberately repeated employee IDs, and 20 original columns. The cleaned CSV contains 1,500 unique synthetic employee records and 22 columns, including two derived group fields.

Run the Week 01 script from this repository's root:

```bash
pip install pandas numpy
python Week_01_HR_Data_Collection_Preparation/code/hr_data_cleaning.py
```

See the Week 01 folder's README and report for details.

## Responsible data handling

Do not upload confidential company data, personal employee information, passwords, API keys or internal documents unless explicitly authorized. Clearly label simulated data. Check YuvaIntern's visibility and submission rules before making the repository public.
