Sonic Mood Classification Engine

A Python-based machine learning project exploring how measurable musical characteristics can be used to classify songs into custom sonic mood categories.

The project investigates the relationship between audio features such as energy, danceability, tempo, valence and acousticness, and how these characteristics can be translated into meaningful mood classifications.

Project status: This project is currently under development. The README describes the intended project direction and current work, but the repository code may not yet reflect all of the features and improvements described here.

Project Overview

The Sonic Mood Classification Engine explores whether subjective concepts such as mood and emotional character can be represented using measurable properties of music.

The project focuses on building a machine learning pipeline that can:

1. Collect and prepare musical feature data
2. Explore relationships between audio characteristics
3. Define custom sonic mood categories
4. Engineer meaningful features for classification
5. Train supervised machine learning models
6. Evaluate model performance
7. Iterate on feature selection and model configuration

Features

* Exploratory data analysis using pandas
* Analysis of audio feature distributions and relationships
* Custom mood category design based on musical characteristics
* Feature engineering for machine learning
* Supervised classification using scikit-learn
* Model evaluation and comparison
* Data visualisation
* Iterative experimentation with features and model configuration

Audio Features

The project works with measurable characteristics of music, including:

* Energy
* Danceability
* Tempo
* Valence
* Acousticness

These features are used to investigate how different combinations of musical characteristics may correspond to different perceived moods.

Machine Learning

The project uses supervised machine learning to classify songs into custom sonic mood categories.

The current workflow includes:

Audio Feature Data
        ↓
Data Preparation
        ↓
Exploratory Data Analysis
        ↓
Feature Engineering
        ↓
Model Training
        ↓
Model Evaluation
        ↓
Feature / Model Iteration

The project uses scikit-learn for model training and evaluation, with experimentation focused on understanding how feature selection and model configuration affect classification performance.

Tech Stack

Programming

* Python

Data Analysis

* pandas
* NumPy

Machine Learning

* scikit-learn

Visualisation

* Matplotlib
* [Add other visualisation library if used]

Project Structure

Sonic-Mood-Classification-Engine/
├── data/
├── notebooks/
├── src/
├── models/
├── README.md
└── requirements.txt

The repository structure may differ from this while the project is being developed.

Installation

Clone the repository:

git clone [repository-url]
cd Sonic-Mood-Classification-Engine

Install the required dependencies:

pip install -r requirements.txt

If a virtual environment is preferred:

python -m venv venv

Activate it on Windows:

venv\Scripts\activate

Then install the dependencies:

pip install -r requirements.txt

Current Development Status

The project is still being actively developed and the repository code is not yet fully aligned with the complete intended project design.

Current work includes exploring the dataset, analysing relationships between musical features, developing custom mood categories and experimenting with supervised classification models.

Future development will focus on improving the classification pipeline, refining the mood definitions, comparing model performance and improving the reliability and usefulness of the resulting predictions.

Future Improvements

Planned improvements include:

* Refining custom sonic mood categories
* Improving feature engineering
* Comparing additional classification models
* More systematic model evaluation
* Improving visualisation of model results
* Experimenting with different combinations of audio features
* Improving prediction reliability
* Integrating the classification engine with a wider music recommendation system

Motivation

This project was created from an interest in the relationship between music, data and emotion.

Rather than treating genres or predefined labels as the only way to describe music, the project explores whether the measurable characteristics of a track can be used to create a more flexible representation of its sonic and emotional character.

Author

Nicole Chibangula

* GitHub: https://github.com/nicochib
* LinkedIn: [LinkedIn URL]