# CS5760 Natural Language Processing - Homework 2


## Student Info

- **Name**: [Sai Revanth Arigela]  
- **ID**: [700761015]




This repository contains solutions to **Homework 2**.  
Each question is answered in a **separate Python file** with explanations in comments and runnable code where required.

---

## Files

- **q1_bayes_rule.py**  
  Explanation of Bayes Rule terms (P(c), P(d|c), P(c|d)) and why denominator P(d) can be ignored.

- **q2_add1_smoothing.py**  
  Computes denominator for add-1 smoothing and smoothed probabilities for words.

- **q3_document_classification.py**  
  Classifies the test document *"predictable no fun"* using smoothed likelihoods and priors.

- **q4_harms_of_classification.py**  
  Explains representational harms, censorship risks, and issues with classifiers on AAE/Indian English.

- **q5_confusion_matrix_metrics.py**  
  Computes per-class precision/recall, macro and micro averages, with Python implementation.

- **q6_bigram_probabilities.py**  
  Calculates sentence probabilities using bigram counts, shows zero-probability problem, and applies Laplace smoothing.

- **q7_backoff_model.py**  
  Implements trigram → bigram backoff for probability estimation.

- **q8_bigram_language_model.py**  
  Implements a bigram language model from a training corpus and tests sentence probabilities.

---

## Usage

Run any file directly with Python 3:

```bash
python q2_add1_smoothing.py
```

Each script prints results clearly for the respective question.

---



