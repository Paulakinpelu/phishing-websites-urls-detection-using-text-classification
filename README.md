# Phishing Websites / URLs Detection using Text Classification

Author: **Paul Akinpelu** (Burton, United Kingdom)

- Homepage: https://paulakinpelu.github.io/
- Google Scholar: https://scholar.google.com/citations?user=SHcDA0QAAAAJ&hl=en
- ORCID: https://orcid.org/0009-0007-4489-5642
- ResearchGate: https://www.researchgate.net/profile/Paul-Akinpelu
- Academia.edu: https://salford.academia.edu/PaulAkinpelu

## Overview

URL feature extraction and text-classification approach to detecting phishing websites and URLs, using the labelled URL datasets in this repository.

## Repository structure

| Path | Description |
|---|---|
| `Phishing_Websites_Detention_URL_Feature_Extraction.ipynb` | Main notebook: URL feature extraction and classification |
| `Feature_URL.csv` | Extracted URL features |
| `online-valid_URLs.csv` | Valid URLs dataset |
| `requirements.txt` | Python dependencies |
| `CITATION.cff` | Citation metadata |
| `LICENSE` | MIT licence |
| `results/` | Results tables and figures (stated values only) |

## How to run

```bash
pip install -r requirements.txt
jupyter notebook Phishing_Websites_Detention_URL_Feature_Extraction.ipynb
```

Then run the cells in order, from the repository root so the CSV paths resolve.

## Results

| Item | Stated result |
|---|---|
| Task | Classification of phishing vs legitimate URLs from extracted features |
| Data | `Feature_URL.csv`, `online-valid_URLs.csv` |
| Quantitative results | _To be added — no metric values were stated in this README; none have been invented. Please supply the notebook outputs to populate this table and any figures._ |

## Citation

Please cite this software using `CITATION.cff`, or:

```bibtex
@software{akinpelu_phishing_url_detection,
  author = {Akinpelu, Paul},
  title = {Phishing Websites / URLs Detection using Text Classification},
  url = {https://github.com/Paulakinpelu/phishing-websites-urls-detection-using-text-classification}, doi = {10.5281/zenodo.25366683}
}
```

## Licence

MIT — see `LICENSE`.

## Run in Google Colab

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Paulakinpelu/phishing-websites-urls-detection-using-text-classification/blob/main/Phishing_Websites_Detention_URL_Feature_Extraction.ipynb)

This opens the latest notebook from the `main` branch on GitHub. In Colab, clone the repository first so the CSV data paths resolve, and install `requirements.txt`.

## Publication

- Word count: 654 words
- Coding: included
- Visualisations: included

Word count visualisation (stated data only):

```text
654 words | ████████████████████████████████████████████████████
```

### Reference (APA 7th edition)

Akinpelu, P. (2026). *Phishing website URL detection using text classification: A reproducible notebook and feature-extraction pipeline* [Preprint]. Zenodo. https://doi.org/10.5281/zenodo.25366683

Save back from Colab with **File → Save a copy in GitHub** to this repository, so GitHub remains the single source of truth.

## ♥ Support

[![♥ Support](https://img.shields.io/badge/%E2%99%A5_Support-Paulakinpelu-ea4aaa?style=for-the-badge&logo=githubsponsors&logoColor=white)](https://github.com/sponsors/Paulakinpelu)

If this project helps you, please consider sponsoring @Paulakinpelu on GitHub Sponsors.
