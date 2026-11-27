import glob
import json
import statistics

summary = {}
for label in ("direct", "container"):
    values = []
    for path in glob.glob(f"B3/outputs/{label}-run-*.txt"):
        with open(path, "r", encoding="utf-8") as handle:
            values.append(json.loads(handle.read())["requests_per_second"])
    summary[label] = {
        "runs": values,
        "mean_requests_per_second": statistics.mean(values) if values else None,
    }

with open("B3/outputs/benchmark-summary.json", "w", encoding="utf-8") as handle:
    json.dump(summary, handle, indent=2)

with open("B3/outputs/benchmark-table.csv", "w", encoding="utf-8") as handle:
    handle.write("Deployment,Run 1 req/s,Run 2 req/s,Run 3 req/s,Mean req/s\n")
    for label in ("direct", "container"):
        values = summary[label]["runs"]
        mean = summary[label]["mean_requests_per_second"]
        handle.write(f"{label},{','.join(f'{value:.2f}' for value in values)},{mean:.2f}\n")
