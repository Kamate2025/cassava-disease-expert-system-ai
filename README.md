# Cassava Disease Expert System

An AI coursework expert system developed in Python and Tkinter to diagnose cassava crop diseases using **forward chaining** inference and **MYCIN certainty factors (CF)**.

## Academic Context

* **Coursework:** Artificial Intelligence / Expert Systems
* **Domain:** Cassava disease diagnostic support
* **Inference Approach:** Rule-based forward chaining with certainty factor propagation and combination

## Key Features

* **Interactive Desktop GUI:** Built with Python and `tkinter` for symptom entry, rule evaluation, and diagnostic output.
* **Forward Chaining Engine:** Evaluates observed symptoms against domain rules to derive conclusions iteratively.
* **Certainty Factors (MYCIN Model):** Tracks confidence levels across uncertain evidence and combines supporting or conflicting rule evidence.
* **Explainable Diagnostics:** Displays inferred diagnoses along with certainty scores and supporting rule traces.

## Prerequisites & Setup

* **Python:** 3.10 or higher
* **GUI Toolkit:** `tkinter` (typically included with standard Python installations; on Debian/Ubuntu/Kali systems, install via `sudo apt install python3-tk` if missing)

## How It Works

1. **Fact Collection:** Users answer symptom questions or select observed plant indicators in the interface.
2. **Rule Matching & Forward Chaining:** Matching rules fire when their conditions are satisfied, updating working memory with derived facts and certainty values.
3. **Certainty Factor Combination:** Multiple rules pointing to the same hypothesis combine certainty factors using MYCIN combination formulas.
4. **Result Presentation:** Ranked diagnoses and certainty factors are presented to the user.

## Limitations & Coursework Scope

This system was created as an academic AI coursework project and is intended for educational and demonstration purposes rather than standalone commercial agronomic advice. Field validation with plant pathologists is recommended for real-world crop decisions.
