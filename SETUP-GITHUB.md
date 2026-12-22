# Quick GitHub Setup (copy-paste into PowerShell)

```powershell
# 1. Open PowerShell as Administrator
cd "D:\interview prep\proserv"

# 2. Initialize the repo
git init
git remote add origin https://github.com/seif6311/proserv-drive-panel-project.git

# 3. Create .gitignore
@"
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
env/
venv/
.venv/
*.egg-info/
dist/
build/

# IDE
.vscode/
.idea/
*.swp
*.swo

# DXF temp files
*.bak

# OS
.DS_Store
Thumbs.db
"@ | Out-File -FilePath .gitignore -Encoding utf8

# 4. Copy CAD drawings (if not already there)
@"
# This file triggers git to track the cad_drawings folder
"@ | Out-File -FilePath "cad_drawings\.gitkeep" -Encoding utf8

# 5. Add, commit, and push
git add .
git commit -m "Initial commit: Project 1 - 3-Drive PROFIdrive Panel CAD

- 4 ISO A3 IEC 60617 electrical schematics (DXF/PDF/PNG)
- S7-1500 PLC program (OB1, OB30, OB86 + reusable blocks)
- WinCC HMI status-circle implementation guide
- Documentation and verification checklists"

git branch -M main
git push -u origin main
```

## After pushing to GitHub

The repo is already configured for **seif6311** — just create the empty repo on GitHub (see step 1) and push.

**Optional GitHub Pages:** The rendered `.png` previews in `cad_drawings/` make great visual documentation on GitHub.

---

## File Map

```
.
├── README.md                          # Main project page
├── LICENSE                            # MIT License
├── .gitignore
├── cad_drawings/                      # Copy of generated schematics
│   ├── Sheet_01_400VAC_Power_and_STO.dxf
│   ├── Sheet_02_24VDC_Redundant_PSU_and_Fusing.dxf
│   ├── Sheet_03_S7_1500_IO_and_Dancer_Sensor.dxf
│   ├── Sheet_04_PROFIBUS_PROFINET_Topology.dxf
│   ├── Sheet_01.png  (preview)
│   ├── Sheet_02.png  (preview)
│   ├── Sheet_03.png  (preview)
│   ├── Sheet_04.png  (preview)
│   └── 3_Drive_Panel_Schematics.pdf
├── docs/
│   └── panel-layout/
│       └── 4-sheet-schematics.md
├── plc_program/                       # (Add SCL files later)
└── hmi/                                 # (Add screenshots later)
```