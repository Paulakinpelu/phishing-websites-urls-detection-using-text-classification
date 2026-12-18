# Phishing Websites / URLs Detection using Text Classification

Author: **Paul Akinpelu** (Burton, United Kingdom)

- Homepage: https://paulakinpelu.github.io/
- Google Scholar: https://scholar.google.com/citations?user=SHcDA0QAAAAJ&hl=en
- ORCID: https://orcid.org/0009-0007-4489-5642
- ResearchGate: https://www.researchgate.net/profile/Paul-Akinpelu
- Academia.edu: https://salford.academia.edu/PaulAkinpelu

## Overview

Text-classification approach to detecting phishing websites and URLs, using the labelled URL datasets in this repository.

## Repository structure

| Path | Description |
|---|---|
| `Phishing_websites_URLs_detection_using_text_classification.ipynb` | Main notebook |
| `phishing_site_urls.csv` | Labelled phishing / legitimate URLs |
| `url_dataset.csv` | URL dataset |
| `requirements.txt` | Python dependencies |
| `CITATION.cff` | Citation metadata |
| `LICENSE` | MIT licence |

## How to run

```bash
pip install -r requirements.txt
jupyter notebook Phishing_websites_URLs_detection_using_text_classification.ipynb
```

Then run the cells in order, from the repository root so the CSV paths resolve.

## Results

| Item | Stated result |
|---|---|
| Task | Binary text classification of phishing vs legitimate URLs |
| Data | `phishing_site_urls.csv`, `url_dataset.csv` |
| Quantitative results | _To be added — no metric values were stated in this README; none have been invented. Please supply the notebook outputs to populate this table and any figures._ |

## Citation

Please cite this software using `CITATION.cff`, or:

```bibtex
@software{akinpelu_phishing_url_detection,
  author = {Akinpelu, Paul},
  title = {Phishing Websites / URLs Detection using Text Classification},
  url = {https://github.com/Paulakinpelu/phishing-websites-urls-detection-using-text-classification}
}
```

## Licence

MIT — see `LICENSE`.
