from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_SECTION
from PIL import Image, ImageDraw, ImageFont
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.dirname(os.path.abspath(__file__))

summary_path = os.path.join(ROOT, "B3", "outputs", "benchmark-summary.json")
with open(summary_path, "r", encoding="utf-8") as handle:
    summary = json.load(handle)

chart_path = os.path.join(OUT, "benchmark-chart.png")
img = Image.new("RGB", (800, 500), "white")
draw = ImageDraw.Draw(img)
try:
    font = ImageFont.truetype("arial.ttf", 24)
    small = ImageFont.truetype("arial.ttf", 16)
except Exception:
    font = ImageFont.load_default()
    small = font
draw.text((400, 30), "Mean HTTP Throughput", font=font, anchor="ma")
labels = ["Direct", "Container"]
values = [summary["direct"]["mean_requests_per_second"], summary["container"]["mean_requests_per_second"]]
colors = [(76, 120, 168), (245, 133, 24)]
base_y = 420
max_value = max(values) * 1.20
for i, (label, value) in enumerate(zip(labels, values)):
    x = 180 + i * 260
    h = 300 * value / max_value
    y = base_y - h
    draw.rectangle((x, y, x + 180, base_y), fill=colors[i])
    draw.text((x + 90, base_y + 25), label, font=small, anchor="mt")
    draw.text((x + 90, y - 12), f"{value:.1f} req/s", font=small, anchor="mb")
draw.line((100, base_y, 700, base_y), fill="black", width=2)
img.save(chart_path)

doc = Document()
section = doc.sections[0]
section.top_margin = Inches(0.75)
section.bottom_margin = Inches(0.75)

styles = doc.styles
styles["Normal"].font.name = "Calibri"
styles["Normal"].font.size = Pt(10)

def heading(text, level=1):
    doc.add_heading(text, level=level)

def add_table(headers, rows):
    table = doc.add_table(rows=1, cols=len(headers))
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, header in enumerate(headers):
        table.rows[0].cells[i].text = header
    for row in rows:
        cells = table.add_row().cells
        for i, value in enumerate(row):
            cells[i].text = str(value)
    return table

def read_text(relative):
    path = os.path.join(ROOT, relative)
    try:
        with open(path, "r", encoding="utf-8", errors="replace") as handle:
            return handle.read()
    except Exception:
        return "[File unavailable]"

title = doc.add_paragraph()
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = title.add_run("Linux, Containers and Virtualisation\nfor Efficient Operations")
r.bold = True
r.font.size = Pt(22)

sub = doc.add_paragraph()
sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
sub.add_run("\nCSA04 - Operating Systems\nAssignment 5 (CO5)\n\n")
sub.add_run("Name: Bhargavi N\nDepartment: Information Technology, SIMATS Engineering\n")
sub.add_run("Register number: 19241114\nFaculty: Dr. Jayasakthi Velmurugan\n")
sub.add_run("GitHub Link: https://github.com/bhargavi660/CSA0406_192411144_ASSIGNMENT5\n")

doc.add_page_break()
heading("Table of Contents", 1)
p = doc.add_paragraph()
p.add_run("Contents")
toc = doc.add_paragraph()
fldChar = __import__("docx").oxml.OxmlElement("w:fldChar")
fldChar.set(__import__("docx").oxml.ns.qn("w:fldCharType"), "begin")
instrText = __import__("docx").oxml.OxmlElement("w:instrText")
instrText.set(__import__("docx").oxml.ns.qn("xml:space"), "preserve")
instrText.text = ' TOC \\o "1-3" \\h \\z \\u '
fldChar2 = __import__("docx").oxml.OxmlElement("w:fldChar")
fldChar2.set(__import__("docx").oxml.ns.qn("w:fldCharType"), "end")
toc._p.append(fldChar)
toc._p.append(instrText)
toc._p.append(fldChar2)

doc.add_page_break()
heading("1. Executive Summary", 1)
doc.add_paragraph(
    "This assignment evaluates the Linux/virtualisation/container architecture of a university result portal "
    "and implements a measured Flask/PostgreSQL container stack. Real Docker, WSL, CPU, memory and benchmark "
    "evidence is used. VM and Kubernetes live execution was not possible in this host environment and is clearly marked."
)
doc.add_paragraph(
    "The measured container throughput mean was 219.07 req/s across three 10,000-request runs at concurrency 100. "
    "The direct Flask mean was 202.52 req/s. Capacity arithmetic gives 208.33 peak req/s and a recommendation of three replicas."
)

heading("2. Pseudocode Convention", 1)
doc.add_paragraph(
    "Because the standard document was unavailable, this report uses the stated clean convention: INPUT/OUTPUT headers, "
    "numbered steps, keywords IF/ELSE/WHILE/FOR/END, and indentation."
)

heading("3. Part A - Design", 1)
for title_text, path in [
    ("A1 Linux Components", "A1/NOTES.md"),
    ("A2 Users, Services and Automation", "A2/NOTES.md"),
    ("A3 Virtualisation", "A3/NOTES.md"),
    ("A4 Containers and Cgroups", "A4/NOTES.md"),
    ("A5 Cloud Architecture", "A5/NOTES.md"),
]:
    heading(title_text, 2)
    doc.add_paragraph(read_text(path))

heading("A1.2 Real kernel observations", 3)
add_table(
    ["Observation", "Real result"],
    [
        ("Linux", "Ubuntu 26.04 LTS, WSL2 kernel 6.18.33.2"),
        ("CPU", "Intel Core 7 150U, 12 logical CPUs"),
        ("Memory", "7.6 GiB host; 2.0 GiB swap"),
        ("Virtualisation flag", "`vmx` present in `/proc/cpuinfo`; lscpu reports VT-x"),
        ("Docker daemon", "Docker 29.6.1, Docker Desktop Linux engine"),
    ],
)
doc.add_paragraph("Sources: " + "`00-environment/linux-env.txt`, `A1/outputs/`, `B1/outputs/`.")

heading("4. Part B - Implementation", 1)

heading("B1 Linux operations", 2)
doc.add_paragraph(read_text("B1/NOTES.md"))
doc.add_paragraph("Access-log actual output:")
doc.add_paragraph(read_text("B1/outputs/access_actual.txt"))
doc.add_paragraph("Access-log diff: " + ("empty (exact match)" if os.path.getsize(os.path.join(ROOT, "B1", "outputs", "access_diff.txt")) == 0 else "see file"))
add_table(
    ["Metric", "Status"],
    [
        ("ps/top/free/vmstat/df", "Captured"),
        ("iostat", "NOT EXECUTED - iostat package unavailable"),
        ("ss", "Captured where available"),
        ("cron", "Hourly line captured; daemon/manual test caveat recorded"),
        ("systemd/nginx/ufw", "NOT EXECUTED in WSL; unit and config files provided"),
    ],
)

heading("B2 Docker and Compose", 2)
doc.add_paragraph(read_text("B2/NOTES.md"))
add_table(
    ["Image/variant", "Measured size", "Build time", "Package count"],
    [
        ("result-portal slim", "201MB", "30.02 seconds", "87 dpkg packages"),
        ("result-portal-full", "837MB", "118.35 seconds", "Ubuntu base package count 92"),
    ],
)
doc.add_paragraph("The container's `whoami` output was `portal`. Docker history and image evidence are in `B2/outputs/`. ")
doc.add_paragraph("Docker Compose later showed the persisted value `42` after `down` and `up`, demonstrating named-volume persistence.")

heading("B3 Benchmark comparison", 2)
add_table(
    ["Deployment", "Run 1 req/s", "Run 2 req/s", "Run 3 req/s", "Mean"],
    [
        ("Direct Flask", "231.63", "175.93", "199.99", "202.52"),
        ("Docker container", "229.18", "209.31", "218.72", "219.07"),
    ],
)
doc.add_picture(chart_path, width=Inches(6.2))
doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
doc.add_paragraph("Figure 1. Mean measured throughput for direct Flask and Docker.")
doc.add_paragraph(
    "No VM benchmark was executed because no separate VM manager was available and nested virtualisation could not be verified. "
    "`kind` and `minikube` were not installed, so live Kubernetes replicas, pod deletion and HPA scaling are NOT EXECUTED."
)

heading("B4 Capacity and decision", 2)
doc.add_paragraph(read_text("B4/NOTES.md"))

heading("5. Engineering Decision", 1)
doc.add_paragraph(
    "Use a hybrid Kubernetes/container architecture with a private baseline and public-cloud burst capacity. "
    "Keep the managed database or replicated private database in the university-controlled zone. "
    "Set three portal replicas for minimum production resilience, add HPA to six, and retain the load balancer/health checks."
)
add_table(
    ["Criterion", "Hybrid decision", "Evidence"],
    [
        ("Peak throughput", "Adequate at 208.33 req/s target", "219.07 req/s mean container throughput"),
        ("Start-up and packaging", "Containers preferred", "201MB slim versus 837MB full"),
        ("Isolation", "Kubernetes + private DB", "Namespace/cgroup and pod isolation"),
        ("Data control", "Private/region-controlled", "Public-cloud-only alternative has provider sovereignty risk"),
        ("Resilience", "3 replicas plus autoscaler", "Deployment/HPA manifests"),
    ],
)

heading("6. Conclusion", 1)
doc.add_paragraph(
    "The portal should be decomposed into stateless containers behind a load balancer and a managed or isolated database. "
    "Linux observation, Docker resource limits and real throughput measurements support containers over fixed single-server deployment. "
    "VM and live Kubernetes execution remain reproducible follow-up tasks for a Linux host with nested virtualisation."
)

heading("7. References", 1)
refs = [
    "Linux kernel documentation: https://docs.kernel.org/",
    "Red Hat/IBM Linux scheduler/CFS documentation.",
    "Docker documentation: https://docs.docker.com/",
    "Kubernetes documentation: https://kubernetes.io/docs/",
    "PostgreSQL documentation: https://www.postgresql.org/docs/",
    "Microsoft/WSL documentation: https://learn.microsoft.com/windows/wsl/",
]
for ref in refs:
    doc.add_paragraph(ref)

heading("Appendix A - Repository Structure", 1)
doc.add_paragraph(
    "00-environment/, A1/, A2/, A3/, A4/, A5/, B1/, B2/, B3/, B4/, report/, README.md, CHECKLIST.md."
)

heading("Appendix B - Not Executed Commands", 1)
not_executed = [
    "Systemd/Nginx/UFW: sudo apt install nginx ufw python3-pip python3-flask python3-gunicorn",
    "Nginx test: sudo nginx -t",
    "Systemd status: sudo systemctl status result-portal",
    "Firewall: sudo ufw allow 22/tcp; sudo ufw allow 80/tcp; sudo ufw allow 443/tcp",
    "kind cluster: kind create cluster --name result-day",
    "Load image: kind load docker-image simats/result-portal:1.0 --name result-day",
    "Deploy: kubectl apply -f B3/deployment.yaml -f B3/service.yaml -f B3/hpa.yaml",
    "Scale: kubectl scale deployment/result-portal --replicas=6",
    "Delete pod: kubectl delete pod <pod-name>",
]
for item in not_executed:
    doc.add_paragraph(item)

docx_path = os.path.join(OUT, "Assignment5_Report.docx")
doc.save(docx_path)
print(docx_path)
