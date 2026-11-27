import json

with open("B3/outputs/benchmark-summary.json", "r", encoding="utf-8") as handle:
    data = json.load(handle)

labels = ["direct", "container"]
values = [data[label]["mean_requests_per_second"] for label in labels]
width, height = 800, 500
left, bottom = 100, 420
chart_height = 300
maximum = max(values) * 1.2
bar_width = 180
colors = ["#4C78A8", "#F58518"]

svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}">']
svg.append('<rect width="100%" height="100%" fill="white"/>')
svg.append('<text x="400" y="35" text-anchor="middle" font-size="22">Mean HTTP Throughput</text>')
for index, (label, value) in enumerate(zip(labels, values)):
    x = 180 + index * 260
    bar_height = chart_height * value / maximum
    y = bottom - bar_height
    svg.append(f'<rect x="{x}" y="{y}" width="{bar_width}" height="{bar_height}" fill="{colors[index]}"/>')
    svg.append(f'<text x="{x + bar_width/2}" y="{bottom + 30}" text-anchor="middle" font-size="16">{label}</text>')
    svg.append(f'<text x="{x + bar_width/2}" y="{y - 10}" text-anchor="middle" font-size="16">{value:.1f} req/s</text>')
svg.append(f'<line x1="{left}" y1="{bottom}" x2="700" y2="{bottom}" stroke="black"/>')
svg.append('</svg>')

with open("B3/outputs/benchmark-chart.svg", "w", encoding="utf-8") as handle:
    handle.write("\n".join(svg))
