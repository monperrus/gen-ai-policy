# Publisher Guidelines on AI-Assisted Scholarly Writing

## Overview

This repository contains data about AI-assistance policies from 11 major scholarly publishers:

- ACM (Association for Computing Machinery)
- Cambridge University Press
- Elsevier
- IEEE
- Nature Portfolio (Springer Nature)
- Oxford University Press
- SAGE Publishing
- Taylor & Francis
- Wiley

## Data Collection

The `download.py` script was used to collect publisher policy pages from the URLs listed in `urls.txt`.

This downloads HTML versions of all policy pages to the `sources-html/` directory. The text versions in `sources-txt/` were extracted from these HTML files for analysis.

