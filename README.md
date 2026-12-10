# Penguin Mass ETL Pipeline Purpose 

This pipeline reads a fixed sample from the Palmer Penguins dataset and produces
penguin counts and average body masses by species and island. It skips missing
or invalid masses, converts grams to kilograms, and reports averages to three
decimal places. The dataset is available under CC0.

## Data source

The sample in `data/penguins_sample.csv` contains eight rows from
[Palmer Penguins](https://allisonhorst.github.io/palmerpenguins/),
published by Allison Horst, Alison Hill, and Kristen Gorman. 

## Architecture
![Penguin Mass ETL architecture](assets/architecture.png)

## Build and run

Start Docker and run these commands from the repository root. No environment
variables or host Python installation are required.

```bash
docker build -t penguin-etl .
mkdir -p output
docker run --rm -v "$PWD/output:/app/output" penguin-etl
```

The results are saved on the host at `output/penguin_mass_summary.csv` and remain available after the container is removed. 
The expected result is in: `expected/penguin_mass_summary.csv`.

## Run the tests

```bash
docker run --rm penguin-etl python -m unittest discover -s tests -v
```

## Extra Credit 

### Run the published image

Run the versioned image from the GitHub Container Registry without building it locally:
```bash
mkdir -p output
docker run --rm --pull=always -v "$PWD/output:/app/output" ghcr.io/sirinarne/penguin-etl:v1.0.0
```

### Run metrics

Each run reports the number of input records read, input records rejected, summary rows written, and elapsed time. The sample run reads **8 records**,
rejects **1** with missing body mass, and writes **3 summary rows**.
Elapsed time varies by run.

## Code credits

Siri Narne developed and tested this project for DS 2022 with Claude
assistance drafting and troubleshooting the pipeline, tests, and Docker
setup, and creating the architecture diagram.

