# Orchestrator demo — data seed capsule

Part of the [Code Ocean orchestration demo](https://github.com/codeocean-nate/co-orchestrator-app)
— its [SETUP.md](https://github.com/codeocean-nate/co-orchestrator-app/blob/main/SETUP.md)
sets the whole demo up on any Code Ocean deployment.
Stages the bundled `sales_data.xlsx` (500 seeded retail transactions + regional targets)
into `/results`. Run it once and capture the computation's results as a data asset to
create the demo's Excel input — this is the standard workaround for the API having no
direct file-upload path.

- **Environment**: any base image; no packages required (`code/run` only uses `cp`).
- **Inputs**: none.
- **Output**: `/results/sales_data.xlsx`.
- `code/make_demo_data.py` regenerates an identical workbook (seeded RNG) if you ever
  need to change the data; requires pandas + numpy + openpyxl.
