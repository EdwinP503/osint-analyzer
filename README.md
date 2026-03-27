# OSINT Analyzer Tool

A cybersecurity-focused tool that analyzes OSINT sources such as threat reports, articles, and writeups to extract actionable intelligence.


## Features
- Extracts IP addresses, domains, and CVEs
- API-based architecture using FastAPI
- Designed for cybersecurity analysts and learners


## Tech Stack
- Python
- FastAPI
- Regex-based parsing


## Future Improvements
- MITRE ATT&CK mapping
- Threat actor identification
- AI-powered summarization

```
osint-analyzer/
│
├── backend/
│   └── app/
│       ├── main.py
│       ├── api/
│       │   └── routes.py
│       ├── services/
│       │   └── analyzer.py
│       └── utils/
│           └── extractors.py
│
├── requirements.txt
└── README.md
```