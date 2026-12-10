import csv
import math
from pathlib import Path
from time import perf_counter



def extract(input_path):
    """Read the input CSV and return one dictionary per row."""
    with open(input_path, newline="", encoding="utf-8") as input_file:
        return list(csv.DictReader(input_file))
def transform(records):
    """Group valid penguin masses by species and island."""
    masses_by_group = {}

    for record in records:
        try:
            mass_g = float(record["body_mass_g"])
        except (TypeError, ValueError):
            continue

        if not math.isfinite(mass_g) or mass_g <= 0:
            continue

        group = (record["species"], record["island"])
        masses_by_group.setdefault(group, []).append(mass_g / 1000)

    summary = []
    for (species, island), masses_kg in sorted(masses_by_group.items()):
        summary.append({
            "species": species,
            "island": island,
            "penguin_count": len(masses_kg),
            "average_mass_kg": sum(masses_kg) / len(masses_kg),
        })

    return summary

def load(summary, output_path):
    """Write the penguin mass summary to a CSV."""
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    columns = ["species", "island", "penguin_count", "average_mass_kg"]

    with output_path.open("w", newline="", encoding="utf-8") as output_file:
        writer = csv.DictWriter(output_file, fieldnames=columns, lineterminator="\n")
        writer.writeheader()

        for row in summary:
            writer.writerow({
                **row,
                "average_mass_kg": f'{row["average_mass_kg"]:.3f}',
            })


def run_pipeline(input_path, output_path):
    """Run the ETL pipeline and print metrics after saving the output."""
    started_at = perf_counter()

    records = extract(input_path)
    summary = transform(records)
    load(summary, output_path)

    accepted = sum(row["penguin_count"] for row in summary)
    rejected = len(records) - accepted
    elapsed = perf_counter() - started_at

    print(f"Input records read: {len(records)}")
    print(f"Input records rejected: {rejected}")
    print(f"Summary rows written: {len(summary)}")
    print(f"Elapsed time: {elapsed:.4f} seconds")



if __name__ == "__main__":
    run_pipeline(
        "data/penguins_sample.csv",
        "output/penguin_mass_summary.csv",
    )
