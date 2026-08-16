# Smart Tumor Diagnosis Benchmarking Portal

## Project Objective

This project performs a comparative evaluation of multiple machine learning classification models for breast cancer diagnosis prediction.

The objective is to determine the most effective classification technique based on standard performance metrics.

---

## Dataset Description

**Dataset Name:** Breast Cancer Wisconsin Dataset

**Source:** Scikit-Learn Built-in Dataset

**Number of Records:** 569

**Number of Features:** 30

**Classification Type:** Binary Classification

### Target Classes

- 0 = Malignant
- 1 = Benign

### Data Quality

- No Missing Values
- No Duplicate Records
- Ready for Machine Learning Processing

---

## Models Evaluated

1. Linear Diagnostic Engine (Logistic Regression)
2. Hierarchical Decision Engine (Decision Tree)
3. Neighborhood Similarity Engine (KNN)
4. Probabilistic Diagnostic Engine (Naive Bayes)
5. Ensemble Forest Engine (Random Forest)

---

## Evaluation Metrics

The following metrics were used:

- Accuracy
- AUC Score
- Precision
- Recall
- F1 Score
- Matthews Correlation Coefficient (MCC)

---

## Performance Summary

| Model | Accuracy |
|---------|---------|
| Ensemble Forest Engine | 0.9649 |
| Linear Diagnostic Engine | 0.9561 |
| Neighborhood Similarity Engine | 0.9298 |
| Hierarchical Decision Engine | 0.9211 |
| Probabilistic Diagnostic Engine | 0.9211 |

---

## Key Observations

### Ensemble Forest Engine

The ensemble-based approach delivered the highest predictive accuracy and demonstrated excellent classification reliability.

### Linear Diagnostic Engine

The logistic regression model produced highly competitive results, indicating strong linear separability within the dataset.

### Neighborhood Similarity Engine

KNN achieved satisfactory performance but was slightly less effective than the best-performing models.

### Hierarchical Decision Engine

Decision Tree produced interpretable classification rules but achieved lower predictive performance.

### Probabilistic Diagnostic Engine

Naive Bayes delivered acceptable performance with efficient computation.

---

## Files Included

- app.py
- requirements.txt
- README.md
- test_data.csv
- model_performance_report.csv
- saved_models/

---

## Streamlit Features

- CSV Upload
- Model Selection
- Prediction Generation
- Download Prediction Results

---

## Author

Jayottam Bhattacharjee

Roll No: 2025DA04052