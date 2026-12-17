# Automated Report Generator

Transform raw CSV/Excel files into polished PDF and Word reports with charts, summaries, and optional AI commentary.

## The Business Problem

**Manual reporting is expensive.**

Business analysts spend 4+ hours per report cleaning data, building charts, formatting documents, and writing executive summaries. This repetitive work delays decisions, introduces errors, and pulls talent away from strategic analysis.

**Our solution:** Upload your data and generate executive-ready reports in 30 seconds.

## Who Uses This

- **Sales Operations** — Weekly pipeline reports, territory performance summaries
- **Financial Analysts** — P&L statements, expense tracking, budget variance reports
- **Inventory Managers** — Stock level analysis, reorder alerts, cost summaries
- **Consultants** — Client-ready deliverables without the manual formatting

## Try the local demo

There is no verified public hosted demo. Run the app below, then choose
**Bundled sample** and select Sales, Financial, or Inventory. Continue to
configuration, review the suggested mapping, select PDF and DOCX, then click
**Generate Report**. No signup, separate sample upload, or API key is needed.
The report-generation flow is the same as for a file you upload.

Sample CSV files: [Sales](sample_data/sales_sample.csv) ·
[Financial](sample_data/financial_sample.csv) ·
[Inventory](sample_data/inventory_sample.csv).

## Screenshot Gallery

| Upload & Validation | Column Mapping | Report Generation |
|---|---|---|
| ![Upload Step](assets/screenshots/01-data-upload.png) | ![Template and Mapping](assets/screenshots/02-column-mapping.png) | ![Generate Report](assets/screenshots/03-report-generation.png) |

## What It Does

- **Multi-format support** — CSV and Excel uploads (`.csv`, `.xlsx`, `.xls`)
- **Intelligent mapping** — Auto-detects and maps columns to template fields
- **Professional visualizations** — Line, bar, and pie charts with consistent styling
- **Executive deliverables** — PDF and Word reports ready for client presentation
- **Smart insights** — Optional AI-powered commentary on your data
- **Batch processing** — Combine multiple files into unified reports

## Crystal-Clear Setup

### 1. Prerequisites

- Python 3.12 recommended
- `pip`

### 2. Install

```bash
git clone https://github.com/sciencenerd-des/upwork-portfolio.git
cd upwork-portfolio/automated-report-generator

python -m venv .venv
source .venv/bin/activate  # Windows (PowerShell): .venv\Scripts\Activate.ps1

pip install -r requirements.txt
```

### 3. (Optional) Enable AI Insights

```bash
export OPENROUTER_API_KEY=your_api_key_here
# Windows (PowerShell): $env:OPENROUTER_API_KEY="your_api_key_here"
```

Get a key from [OpenRouter](https://openrouter.ai/).

### 4. Run

```bash
streamlit run app.py
```

Open `http://localhost:8501`.

### 5. First Run Checklist

1. Pick **Bundled sample**, then **Sales performance**.
2. Continue to configuration and confirm **Sales Report**.
3. Keep auto-mapped columns
4. Click `Generate Report`
5. Download PDF and DOCX

## Usage Flow

1. Upload one or more files
2. Select report type (Sales, Financial, Inventory)
3. Review auto-mapped columns
4. Toggle AI insights/output formats
5. Generate and download reports

## Report Templates

### Sales Report
**Best for:** Revenue tracking, product performance, sales team metrics

**Required columns:** `Date`, `Product`, `Revenue`

### Financial Report
**Best for:** Expense management, budget tracking, financial summaries

**Required columns:** `Date`, `Category`, `Amount`, `Transaction Type`

### Inventory Report
**Best for:** Stock management, reorder planning, cost analysis

**Required columns:** `Product`, `Quantity`, `Reorder Level`, `Unit Cost`

## Data handling

- The app reads uploaded inputs from the Streamlit session rather than creating
  separate input files. Generated outputs use a temporary server directory and
  remain available as downloads in the current session.
- Bundled samples always run without an AI service. If you upload your own data,
  external AI is off by default. Enabling Executive Insights with an OpenRouter
  key configured sends report metrics and selected context to OpenRouter.
- Run locally and use synthetic samples for public walkthroughs. Do not upload
  confidential data to a public or unreviewed deployment.

## Architecture Diagram

```text
┌──────────────────────────────┐
│ Streamlit UI (app.py)        │
│ - Upload                     │
│ - Mapping                    │
│ - Options                    │
└──────────────┬───────────────┘
               │
               v
┌──────────────────────────────┐
│ Data Processor               │
│ src/data_processor.py        │
│ - load/merge/validate        │
│ - infer column types         │
└──────────────┬───────────────┘
               │
               ├─────────────┐
               v             v
┌─────────────────────┐   ┌─────────────────────┐
│ Chart Generator     │   │ AI Insights         │
│ src/chart_generator │   │ src/ai_insights.py  │
│ - line/bar/pie      │   │ - OpenRouter (opt.) │
└──────────┬──────────┘   └──────────┬──────────┘
           └──────────────┬──────────┘
                          v
               ┌──────────────────────────┐
               │ Report Builder           │
               │ src/report_builder.py    │
               │ - PDF (ReportLab)        │
               │ - DOCX (python-docx)     │
               └──────────┬───────────────┘
                          v
               ┌──────────────────────────┐
               │ Download Artifacts       │
               │ - *.pdf                  │
               │ - *.docx                 │
               └──────────────────────────┘
```

## Project Structure

```text
automated-report-generator/
├── app.py
├── requirements.txt
├── config/
│   ├── templates.yaml
│   └── styles.yaml
├── sample_data/
├── src/
│   ├── data_processor.py
│   ├── chart_generator.py
│   ├── ai_insights.py
│   └── report_builder.py
├── templates/
└── tests/
```

## Tests

```bash
python -m pytest tests/ -v
```

## Tech Stack

- Streamlit
- Pandas
- Matplotlib + Seaborn
- ReportLab
- python-docx
- OpenRouter API (optional)

## License

MIT

## Monthly KPI reporting pilot

For a first recurring engagement, agree on the reporting period, one input CSV
schema, and the three to five KPIs before promising automation. Run the Sales
sample as the demonstration, then map an approved monthly export to the
template. Reconcile the totals to the source export, review the charts and
written summary, and deliver the PDF plus editable DOCX. Keep delivery manual
until the client has approved handling, storage, and recipients. This repository
does not yet schedule or send reports.
