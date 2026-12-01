# Vision Language Model Practive
How many labeled OCT scans does a small open vision-language model need to match a 31B model and a task-specific CNN, and does training on the bigger model's outputs help when labels are scarce?

The task: given one OCT B-scan, produce a structured JSON grading report (diagnosis plus the findings behind it).

## Public data only used for this project
https://zenodo.org/records/10839556 OCTDL (2024) Dataset.
+ OCTDL.zip
+ OCTDT_labels.csv
https://data.mendeley.com/datasets/rscbjbr9sj/3
+ ZhangLabData.zip

https://arxiv.org/abs/2312.08255

Kermany D, Goldbaum M, Cai W et al. Identifying Medical Diagnoses and Treatable Diseases by Image-Based Deep Learning. Cell. 2018; 172(5):1122-1131. doi:10.1016/j.cell.2018.02.010.

## Hardware, OS, Software
RTX 2070
Ubuntu 24.04
VIM
VS Code

## Development Software
Python v3.12.3
Ollama v0.40.19
Student1 Model qwen3-vl:8b-instruct


## Phases
+ Get Data and Baseline
+ Eval and 0-shot 
+ Learning Curves
+ Distillation and Ablation
+ Write Up

## Data
Download data into `data/download` directory and unzip

Kermany data is VERY large at over 7GB and not all of it is OCT! 

## Project Map
```text
vlm/
├── pyproject.toml #project requirements
├── README.md # This File!
└── data/ # Where I am storing the data
    └── download/
        ├── CellData/ # Subfolders not listed. Look at the Data for more info
        └── OCTDL/ #Subfolders not listed. Look at the Data for more info
└── documents/
    ├── Plan.md  # My Plan aka what I want to do
    ├── Updates.md # What I've done so far
    ├── lessons.md # What I've learned
    └── ollama.md # Brief Ollama startup instructions
└── src/
    ├── vlm/  # first vlm is the github repo name, this one is for the package name.  Not planning on a package, but you never know 
    └── utils/ # eventualy something will be here. But not now
└── experiments/  # this is where I will start.
    └── experiment1/
└── scripts/ # one off scripts 
    └── heartbeat.py  # tests if ollama is up and running with a picture.  I used that last image from OCTDL
       
```
