# Personal Expense and Budget Analyzer

> **Course:** Computational Thinking and Programming (`2026CSAE100`)  
> **Institution:** School of Computer Science Engineering and Technology (SCSET), Bennett University  
> **Program:** B.Tech CSE — Section 57 | **Academic Year:** 2026–27  
> **Deliverable:** Collaborative Python Project (Milestone 1 & Milestone 2 + Integrated EL Activities 3–7)

---

## Overview

College students and young earners often manage a fixed monthly allowance across daily categories like food, commuting/fuel, academics, shopping, and utilities. Manual logs and mental tracking are error-prone and usually catch overspending only at the end of the month.

**Personal Expense and Budget Analyzer** is a beginner-friendly, zero-dependency Python command-line application that records categorized expenses, stores them permanently in a CSV file, ranks spending categories from highest to lowest, and triggers automated 4-tier rule-based budget alerts.

---

## Key Features

1. **Expense Record Management:** Add, display, search by category, and delete expense records with strict input validation (unique positive IDs, `YYYY-MM-DD` date format, allowed categories, non-empty descriptions, and positive rupee amounts).
2. **Monthly Budget Summary:** Automatically calculates total monthly spend, budget utilization percentage, remaining savings, and overall financial status against a default monthly budget of **Rs. 15,000**.
3. **Category Expenditure Analysis & Ranking:** Aggregates spending across all five categories, computes each category's percentage share of total expenditure, and ranks categories from highest to lowest using `ranking.sort(reverse=True)`.
4. **Rule-Based Budget Alerts:** Compares actual category spending against predefined monthly limits and prints actionable `[ALERT]` and `[WATCH]` recommendations.
5. **Persistent CSV Storage:** Automatically initializes `expenses.csv` with 8 sample records on first run and saves updates immediately after every addition or deletion using Python's built-in `csv` and `os` modules.

### Predefined Monthly Budget & Status Scale

| Category | Monthly Budget Limit |
| :--- | :---: |
| Food | Rs. 4,500 |
| Shopping | Rs. 3,000 |
| Transport | Rs. 2,500 |
| Academics | Rs. 2,500 |
| Utilities | Rs. 2,500 |
| **Total Monthly Budget** | **Rs. 15,000** |

**Budget Utilization Status Scale (`get_status()`):**
- **Safe:** Below `60%`
- **Moderate:** `60% – 79.99%`
- **Warning:** `80% – 99.99%` → triggers `[WATCH]` caution
- **Over-Budget:** `100%` and above → triggers `[ALERT]` spending pause tip

---

## Integrated Experiential Learning Activities (Activities 3–7)

All five remaining Experiential Learning Activities are integrated directly into the Milestone 2 Report and Presentation inside [`docs/`](docs/):

| EL Activity | Integration Summary | Evidence Location |
| :--- | :--- | :--- |
| **Activity 3: Problem Decomposition Workshop** | Decomposes monthly budgeting into 5 sub-problems mapped to 14 isolated Python functions. | Report Section 9 & Presentation Slide 3 |
| **Activity 4: Card Sorting Activity** | Sorts 18 raw system cards into 4 architectural clusters and justifies algorithmic/storage trade-offs. | Report Section 10 & Presentation Slide 4 |
| **Activity 5: Decision Tree Design** | Models nested conditional alert thresholds (`>=100%`, `>=80%`, `>=60%`) and menu routing flowcharts. | Report Section 11 & Presentation Slide 5 |
| **Activity 6: Object Modeling with Paper Cards** | Models 5 CRC/UML domain entities (`FinancialRecord`, `Expense`, `BudgetCategory`, `ExpenseRepository`, `BudgetAnalyzer`) illustrating encapsulation, inheritance, and composition. | Report Section 12 & Presentation Slide 6 |
| **Activity 7: Data Interpretation Challenge** | Analyzes the 8-transaction dataset (`Rs. 11,519` spent / `76.79%` used / `Rs. 3,481` saved) with statistical summaries, charts, and 4 actionable insights. | Report Section 13 & Presentation Slide 7 |

---

## Repository Structure

```text
Personal-Expense-and-Budget-Analyzer/
├── README.md                                                        # Project overview & setup guide
├── CONTRIBUTIONS.md                                                 # Team roles, module ownership & EL activity breakdown
├── .gitignore                                                       # Standard Python & macOS ignores
├── expense_analyzer.py                                              # Complete Python CLI source code (14 functions)
├── expenses.csv                                                     # Sample CSV dataset (8 monthly transactions)
└── docs/
    ├── Personal_Expense_and_Budget_Analyzer_Milestone1_Report.docx  # Milestone 1 Proposal & Initial Prototype Report
    ├── Personal_Expense_and_Budget_Analyzer_Milestone2_Final_Report.docx # Final Report with Integrated EL Activities 3–7
    └── Personal_Expense_and_Budget_Analyzer_Presentation.pdf        # 12-Slide Milestone 2 Evaluation Deck
```

---

## Getting Started

### Prerequisites
- **Python 3.x** (no external packages required — uses only Python standard libraries `csv` and `os`)

### Run Locally

```bash
# 1. Clone the repository
git clone https://github.com/Swayam2276/Personal-Expense-and-Budget-Analyzer.git
cd Personal-Expense-and-Budget-Analyzer

# 2. Run the application
python3 expense_analyzer.py
```

### Sample Console Output

```text
PERSONAL EXPENSE AND BUDGET ANALYZER
1. Add Expense
2. Display Expenses
3. Search Expenses by Category
4. Category Expenditure Analysis and Ranking
5. Budget Comparison and Alerts
6. Delete Expense
7. Exit
Enter your choice: 4

--- Category Ranking (Highest to Lowest) ---
Rank 1: Food - Rs. 4700.0 (40.8% of total) [Over-Budget]
Rank 2: Shopping - Rs. 2650.0 (23.01% of total) [Warning]
Rank 3: Academics - Rs. 1800.0 (15.63% of total) [Moderate]
Rank 4: Transport - Rs. 1570.0 (13.63% of total) [Moderate]
Rank 5: Utilities - Rs. 799.0 (6.94% of total) [Safe]
Highest Spending Category: Food - Rs. 4700.0
Average Spend per Category: Rs. 2303.8
```

---

## Testing Summary

All **7 test cases** were executed and verified on `expense_analyzer.py` (full details in Report Section 7):

- **Normal Cases:** Adding Expense ID `109` (`Transport`, Rs. `430`) and deleting Expense ID `104` (`Shopping`), verifying live list and CSV updates.
- **Boundary Case:** Verifying that `Transport` hitting exactly `80.0%` (`Rs. 2,000 / Rs. 2,500`) triggers `Warning` and `[WATCH]`.
- **Invalid Input Cases:** Rejecting negative/zero/non-numeric amounts (`-500`, `abc`, `0`) and invalid menu choice (`9`) without crashing.
- **Special Cases:** Rejecting duplicate Expense ID (`101`) and handling deletion of non-existent ID (`999`) gracefully.

---

## Team Members

See [`CONTRIBUTIONS.md`](CONTRIBUTIONS.md) for the complete function-level and EL activity responsibility breakdown.

| Role | Name | Enrollment Number |
| :--- | :--- | :--- |
| **Team Leader** | Swayam | `S26CSEU3364` |
| **Team Member 2** | Rajiv Ranjan | `S26CSEU3340` |
| **Team Member 3** | Sourav Balhara | `S26CSEU3354` |
| **Team Member 4** | Abhav Thapar | `S26CSEU3356` |

---

## Future Improvements

- Embed interactive `matplotlib` bar and pie charts directly into the CLI menu.
- Refactor procedural dictionaries into the OOP classes modeled in EL Activity 6 (`FinancialRecord`, `Expense`, `BudgetCategory`, `ExpenseRepository`, `BudgetAnalyzer`).
- Add expense record editing, customizable category limits, and multi-month trend comparisons.

---

## Acknowledgements & Declaration

- **References:** Python 3 Official Documentation (`csv`, `os.path`, Errors and Exceptions) and Matplotlib Documentation.
- **AI Tool Consulted:** Gemini (Google) — consulted for code structuring, EL activity diagrams, test verification, and documentation formatting.
- **Declaration:** All team members confirm that they understand the submitted source code, test cases, and integrated Experiential Learning Activities (3–7).
