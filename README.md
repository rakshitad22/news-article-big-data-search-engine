<div align="center">

# ⚡ NEWS INTELLIGENCE

### Big Data Search & Analytics Platform

**A MongoDB-powered Big Data Analytics system for storing, searching, analyzing, and visualizing 50,000+ news articles.**

<br>

<a href="#-features">
  <img src="https://img.shields.io/badge/Features-00F5FF?style=for-the-badge&logoColor=white" alt="Features">
</a>
<a href="#-technology-stack">
  <img src="https://img.shields.io/badge/Tech%20Stack-7C3AED?style=for-the-badge&logoColor=white" alt="Tech Stack">
</a>
<a href="#-installation">
  <img src="https://img.shields.io/badge/Setup-22D3EE?style=for-the-badge&logoColor=white" alt="Setup">
</a>
<a href="#-project-architecture">
  <img src="https://img.shields.io/badge/Architecture-EC4899?style=for-the-badge&logoColor=white" alt="Architecture">
</a>

<br><br>

<img src="https://img.shields.io/badge/Python-3.11+-3776AB?style=flat-square&logo=python&logoColor=white">
<img src="https://img.shields.io/badge/MongoDB-Atlas-47A248?style=flat-square&logo=mongodb&logoColor=white">
<img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white">
<img src="https://img.shields.io/badge/Plotly-3F4F75?style=flat-square&logo=plotly&logoColor=white">
<img src="https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas&logoColor=white">

<br>

<img src="https://img.shields.io/badge/Articles-50%2C000%2B-00F5FF?style=flat-square">
<img src="https://img.shields.io/badge/Categories-9-7C3AED?style=flat-square">
<img src="https://img.shields.io/badge/Search-Full--Text-22D3EE?style=flat-square">
<img src="https://img.shields.io/badge/Reports-PDF-EC4899?style=flat-square">

</div>

---

## 🧭 Navigation

<p align="center">

<a href="#-overview">Overview</a> •
<a href="#-features">Features</a> •
<a href="#-architecture">Architecture</a> •
<a href="#-technology-stack">Technology</a> •
<a href="#-installation">Installation</a> •
<a href="#-usage">Usage</a> •
<a href="#-analytics">Analytics</a> •
<a href="#-project-structure">Structure</a> •
<a href="#-future-scope">Future Scope</a>

</p>

---

## 🚀 Overview

**News Intelligence** is an academic-grade **Big Data Analytics platform** designed to store, index, search, analyze, and visualize large-scale news datasets.

The system uses **MongoDB** as its primary data layer and provides a high-performance **full-text search engine**, server-side aggregation pipelines, interactive analytics dashboards, and automated PDF reporting.

### 🎯 Project Objective

> Build a scalable news analytics platform capable of efficiently handling **50,000+ articles** while providing powerful search, visualization, trend analysis, and reporting capabilities.

---

## ✨ Features

<table>
<tr>
<td width="50%">

### 🗄️ Large-Scale Storage

- 50,000+ news articles
- MongoDB Atlas storage
- Bulk document insertion
- Structured article schema
- Scalable architecture

</td>

<td width="50%">

### 🔎 Full-Text Search

- MongoDB `$text` search
- Relevance scoring
- Text-score ranking
- Weighted title/content search
- Keyword highlighting

</td>
</tr>

<tr>
<td>

### 📊 Publisher Analytics

- Publisher distribution
- Top publisher identification
- Monthly publishing trends
- Aggregation-based analysis

</td>

<td>

### 🗂️ Category Analytics

- 9 major categories
- Category distribution
- Volume comparison
- Market-share visualization

</td>
</tr>

<tr>
<td>

### 📈 Trend Analysis

- Monthly article volume
- Keyword trend tracking
- Time-series visualization
- Category filtering

</td>

<td>

### 📄 PDF Reporting

- Automated ReportLab reports
- Dataset summary
- Analytics charts
- Search methodology
- Key insights

</td>
</tr>
</table>

---

## 🧠 Big Data Capabilities

The project demonstrates important **Big Data Analytics concepts** through MongoDB.

| Capability | Implementation |
|---|---|
| Large Dataset | 50,000+ articles |
| Data Storage | MongoDB |
| Indexing | Text + field indexes |
| Search | MongoDB `$text` |
| Processing | Aggregation Pipelines |
| Analytics | Pandas + MongoDB |
| Visualization | Plotly |
| Reporting | ReportLab |
| Data Generation | Faker |
| Dashboard | Streamlit |

---

## 🏗️ Architecture

```text
                  ┌─────────────────────┐
                  │   News Data Source  │
                  │   Faker / Dataset   │
                  └──────────┬──────────┘
                             │
                             ▼
                  ┌─────────────────────┐
                  │   Bulk Data Seeder  │
                  │      PyMongo        │
                  └──────────┬──────────┘
                             │
                             ▼
             ┌──────────────────────────────┐
             │        MongoDB Atlas         │
             │                              │
             │  Articles Collection         │
             │  Text Index                  │
             │  Field Indexes                │
             └──────────────┬───────────────┘
                            │
              ┌─────────────┼──────────────┐
              │             │              │
              ▼             ▼              ▼
        ┌──────────┐  ┌────────────┐  ┌────────────┐
        │  Search  │  │ Analytics  │  │  Reports   │
        │  Engine  │  │ Pipelines  │  │  ReportLab │
        └────┬─────┘  └─────┬──────┘  └─────┬──────┘
             │              │               │
             └──────────────┼───────────────┘
                            ▼
                 ┌─────────────────────┐
                 │ Streamlit Dashboard │
                 │                     │
                 │ Search              │
                 │ Charts              │
                 │ Trends              │
                 │ Insights            │
                 │ Reports             │
                 └─────────────────────┘
