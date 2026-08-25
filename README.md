# 📱 Social Media Scraper — X (Twitter)

> A Python-based web scraping project using Playwright to collect, filter, deduplicate, and structure Indonesian-language posts from X (formerly Twitter) for downstream social media analysis.

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![Playwright](https://img.shields.io/badge/Playwright-2EAD33?style=flat&logo=playwright&logoColor=white)
![Web Scraping](https://img.shields.io/badge/Web%20Scraping-4E79A7?style=flat)
![Data Collection](https://img.shields.io/badge/Data%20Collection-59A14F?style=flat)
![Social Media Analytics](https://img.shields.io/badge/Social%20Media%20Analytics-E15759?style=flat)

---

## 📌 Overview

This project demonstrates an automated workflow for collecting social media data from **X (formerly Twitter)** using browser automation with **Playwright**.

The scraper searches for specific Indonesian-language keywords within a defined date range, extracts relevant posts, removes unwanted content and duplicates, and stores the results in a structured CSV dataset.

The collected dataset can then be used for downstream tasks such as:

- Exploratory data analysis
- Trend analysis
- Social media monitoring
- Topic analysis
- Sentiment analysis
- Public conversation analysis

The overall workflow is:

```text
X (Twitter)
     ↓
Keyword Search
     ↓
Date & Language Filtering
     ↓
Post Extraction
     ↓
Content Filtering
     ↓
Duplicate Removal
     ↓
Structured CSV Dataset
     ↓
Further Analysis
