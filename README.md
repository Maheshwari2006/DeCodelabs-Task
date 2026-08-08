# 🤖 DecodeLabs Artificial Intelligence Projects

This repository contains the three Artificial Intelligence projects completed as part of the **DecodeLabs Artificial Intelligence Industrial Training Kit (Batch 2026)**.

The projects progress from foundational rule-based AI to supervised machine learning and finally to a content-based recommendation system.

## 📚 Projects

| # | Project | Main Concepts |
|---|---|---|
| 1 | Rule-Based AI Chatbot | Control flow, rules, dictionaries, input sanitization |
| 2 | Data Classification Using AI | Iris dataset, scaling, train-test split, KNN, evaluation |
| 3 | Tech Stack & Career Recommender | TF-IDF, Cosine Similarity, ranking, Top-N recommendation |

## 🔗 Project Progression

```text
Project 1
Rule-Based AI
     ↓
Project 2
Supervised Machine Learning
     ↓
Project 3
Recommendation System
```

---

# 1. 🤖 Rule-Based AI Chatbot

A lightweight **rule-based Artificial Intelligence chatbot** developed as **Project 1 of the DecodeLabs Artificial Intelligence Industrial Training Kit (Batch 2026)**.

The project focuses on the foundational AI concepts of **control flow, decision-making logic, input sanitization, dictionary-based response lookup, continuous interaction loops, fallback handling, and clean program termination**.

According to the project specification, the chatbot must respond to predefined user inputs, handle greetings and exit commands, use conditional/rule-based logic, and operate in a continuous loop.

---

## 📌 Project Objective

The goal of this project is to create a simple chatbot that simulates basic human interaction through explicitly programmed rules.

Unlike machine-learning systems, this chatbot does not learn from data. Its behavior is controlled by predefined instructions.

### Main objectives

- Accept user input continuously.
- Normalize the input by handling case and whitespace.
- Match predefined user intents or commands.
- Return an appropriate response.
- Provide a fallback response for unknown inputs.
- Allow the user to terminate the chatbot cleanly.

The training material describes Project 1 as the **foundation phase** focused on control flow and explicit `if-else`/rule-based decision making.

---

## ✨ Key Features

- 🖥️ Command-line interface
- 🔄 Continuous `while` loop
- 🧹 Input sanitization using lowercase conversion and whitespace removal
- 📚 Dictionary-based knowledge base
- 🧠 Rule-based response selection
- 🛡️ Fallback response for unknown inputs
- 🚪 Explicit exit strategy
- ⚡ Fast deterministic response
- 🔍 Fully explainable behavior

---

## 🏗️ Architecture

```text
                ┌─────────────────────┐
                │     User Input      │
                └──────────┬──────────┘
                           │
                           ▼
                ┌─────────────────────┐
                │ Input Sanitization  │
                │ lower() + strip()   │
                └──────────┬──────────┘
                           │
                           ▼
                ┌─────────────────────┐
                │  Rule / Dictionary  │
                │    Knowledge Base   │
                └──────────┬──────────┘
                           │
                    Match Found?
                      /        \
                    YES         NO
                    │            │
                    ▼            ▼
             Predefined      Fallback
              Response       Response
                    │            │
                    └─────┬──────┘
                          │
                          ▼
                  Exit Command?
                    /       \
                  YES        NO
                   │          │
                   ▼          │
                  END ◄───────┘
```

The project material also presents an **Input → Process → Output** architecture: the input is sanitized, the rule/knowledge base performs deterministic matching, and the response is produced.

---

## 🧠 How It Works

### 1. Input

The user enters a message such as:

```text
hello
```

or:

```text
bye
```

### 2. Sanitization

The raw input is normalized:

```python
raw_input = input("You: ")
clean_input = raw_input.lower().strip()
```

This allows inputs such as:

```text
Hello
HELLO
 hello
```

to be treated consistently as:

```text
hello
```

### 3. Knowledge Base

The chatbot stores predefined responses using a dictionary.

Example shown in the training material:

```python
responses = {
    "hello": "Hi there!",
    "bye": "Goodbye!"
}
```

### 4. Lookup

A dictionary lookup can provide both matching and fallback behavior:

```python
reply = responses.get(
    clean_input,
    "I do not understand."
)
```

### 5. Continuous Interaction

The chatbot remains active until the user enters the configured exit command.

Conceptually:

```python
while True:
    user_input = get_input()

    if user_input == "exit":
        break

    process(user_input)
```

---

## 🔄 Processing Pipeline

```text
User Message
     ↓
lower()
     ↓
strip()
     ↓
Rule / Dictionary Lookup
     ↓
 ┌───────────────┐
 │ Match Found?  │
 └───────┬───────┘
         │
    ┌────┴────┐
    │         │
   Yes        No
    │         │
    ▼         ▼
Response   Fallback
    │         │
    └────┬────┘
         ▼
   Continue Loop
         │
         ▼
    Exit Command?
```

---

## 💻 Example Implementation

A minimal implementation following the project specification can be structured as:

```python
responses = {
    "hello": "Hi there!",
    "bye": "Goodbye!"
}

while True:
    raw_input = input("You: ")
    clean_input = raw_input.lower().strip()

    if clean_input == "exit":
        print("Bot: Goodbye!")
        break

    reply = responses.get(
        clean_input,
        "I do not understand."
    )

    print(f"Bot: {reply}")
```

The training material specifies a knowledge base with **5+ intents** for the completed project. The example above shows the lookup mechanism illustrated in the material; additional intents can be added to the dictionary.

---

## 🖥️ Sample CLI Interaction

```text
==============================
     RULE-BASED AI CHATBOT
==============================

You: hello
Bot: Hi there!

You: bye
Bot: Goodbye!

You: something unknown
Bot: I do not understand.

You: exit
Bot: Goodbye!
```

---

## 🛠️ Technology Stack

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)

| Technology | Purpose |
|---|---|
| Python | Application development |
| Dictionary | Knowledge base / response mapping |
| `input()` | User interaction |
| `while` loop | Continuous conversation |
| `if` condition | Exit and decision logic |
| `.lower()` | Case normalization |
| `.strip()` | Whitespace normalization |
| `.get()` | Lookup with fallback |

No external machine-learning library is required for the basic rule-based implementation.

---

## 📁 Recommended Project Structure

```text
Rule-Based-AI-Chatbot/
│
├── chatbot.py
├── README.md
└── requirements.txt
```

Because the chatbot is based on Python's built-in functionality, `requirements.txt` can remain empty or document that no third-party dependency is required.

---

## ▶️ Installation

### Prerequisites

Install Python 3.x.

Verify:

```bash
python --version
```

### Run

```bash
python chatbot.py
```

---

## 🧪 Test Cases

| Test | Input | Expected Behavior |
|---|---|---|
| 1 | `hello` | Greeting response |
| 2 | `Hello` | Same greeting after normalization |
| 3 | ` hello ` | Same greeting after whitespace removal |
| 4 | `bye` | Exit/goodbye response |
| 5 | Unknown text | Fallback response |
| 6 | `exit` | Cleanly terminates the loop |

---

## ⚡ Complexity

Dictionary lookup is generally efficient:

```text
Average lookup: O(1)
```

A long chain of `if-elif` rules can require checking multiple conditions, while a dictionary provides direct key-based lookup.

---

## ✅ Advantages

- Simple to understand.
- Easy to implement.
- Fully deterministic.
- Easy to debug.
- Transparent decision-making.
- No training dataset is required.
- No external AI API is required.
- Very fast for a small rule set.

---

## ⚠️ Limitations

- Cannot learn automatically.
- Limited to predefined inputs/rules.
- Does not understand natural language semantics.
- Vocabulary must be explicitly defined.
- Large rule sets can become difficult to maintain.
- Unexpected phrasing may trigger the fallback response.

---

## 🚀 Future Enhancements

The training material encourages experimentation such as:

- Expanding the chatbot vocabulary.
- Adding nested conditions.
- Adding more intents.
- Giving the chatbot a unique personality.
- Adding context-aware responses.
- Adding a GUI.
- Adding speech input/output.
- Replacing exact matching with NLP intent classification.
- Combining deterministic rules with an LLM as a fallback.

A hybrid architecture can be:

```text
User Input
    ↓
Rule Match?
 ┌──┴─────┐
YES      NO
 │        │
 ▼        ▼
Rule     NLP / LLM
Response  Layer
```

---

## 🎓 Learning Outcomes

This project demonstrates:

- Control flow
- Conditional statements
- Loops
- Dictionaries
- Input handling
- String normalization
- Decision-making logic
- Basic AI concepts
- Deterministic system design

The project material positions this as the foundational milestone before moving to supervised learning and recommendation systems.

---

## 📚 Training Reference

This README is based on the uploaded **DecodeLabs Artificial Intelligence Project 1** training material. The specification identifies the project as a Rule-Based AI Chatbot and requires greetings/exit handling, rule-based responses, and a continuous loop. fileciteturn2file1

The implementation-oriented slides show input sanitization with `lower()`/`strip()`, a continuous `while` loop, a dictionary knowledge base, fallback handling, and an explicit exit strategy. fileciteturn3file0 fileciteturn4file0

---

## 📄 License

This project is intended as an educational implementation for the DecodeLabs Artificial Intelligence training project.

---

## 👩‍💻 Author

**Maheshwari Dilip Rewatkar**

Artificial Intelligence Engineering Student

---

# 2. 🌸 Data Classification Using AI

A basic **supervised machine-learning classification project** developed as **Project 2 of the DecodeLabs Artificial Intelligence Industrial Training Kit (Batch 2026)**.

The project introduces the fundamental machine-learning pipeline of **dataset preparation, feature scaling, train-test splitting, K-Nearest Neighbors (KNN) classification, prediction, and model evaluation**.

The training material uses the **Iris dataset** as the benchmark dataset and demonstrates a KNN classifier with `n_neighbors=5`.

---

## 📌 Project Objective

The goal is to build a basic classification model using a small dataset.

The project requirements are:

- Load and understand a dataset.
- Split the data into training and testing sets.
- Apply a simple classification algorithm.
- Train the model.
- Generate predictions.
- Validate model performance.

The project is explicitly positioned as the **predictive phase**, moving from rule-based logic to **supervised learning**.

---

## ✨ Key Features

- 🌸 Iris dataset classification
- 📊 Four numerical input dimensions
- 🏷️ Three target classes
- ⚖️ Feature scaling using StandardScaler
- ✂️ Train-test split
- 🤖 K-Nearest Neighbors classifier
- 🔮 Model prediction
- 📋 Confusion matrix
- 📈 Precision, recall and F1-score evaluation
- 🧪 Model validation on unseen test data

---

## 📊 Dataset

The training material identifies the **Iris benchmark** as:

| Property | Value |
|---|---:|
| Samples | 150 |
| Classes | 3 |
| Feature dimensions | 4 |

The four measured features are:

1. Sepal Length
2. Sepal Width
3. Petal Length
4. Petal Width

The three classes are:

- Setosa
- Versicolor
- Virginica

---

## 🏗️ System Architecture

```text
              ┌──────────────────┐
              │   Iris Dataset   │
              └────────┬─────────┘
                       │
                       ▼
              ┌──────────────────┐
              │ Feature Selection│
              │   4 Dimensions   │
              └────────┬─────────┘
                       │
                       ▼
              ┌──────────────────┐
              │ StandardScaler   │
              │ Feature Scaling  │
              └────────┬─────────┘
                       │
                       ▼
              ┌──────────────────┐
              │  Train-Test      │
              │      Split       │
              │      80/20       │
              └────────┬─────────┘
                       │
                       ▼
              ┌──────────────────┐
              │ KNN Classifier   │
              │   K = 5          │
              └────────┬─────────┘
                       │
                       ▼
              ┌──────────────────┐
              │    Prediction    │
              └────────┬─────────┘
                       │
                       ▼
              ┌──────────────────┐
              │    Evaluation    │
              │ Confusion Matrix │
              │ Precision/Recall │
              │    F1 Score      │
              └──────────────────┘
```

The architecture slide in the supplied material summarizes the pipeline as **Iris domain → feature scaling → train-test split → KNN → confusion matrix and F1 score**. fileciteturn3file1

---

## 🔄 Machine Learning Workflow

### Step 1 — Load the Dataset

The Iris dataset provides labeled examples.

Each row contains four measurements and a class label.

```text
Features:
Sepal Length
Sepal Width
Petal Length
Petal Width

Target:
Setosa / Versicolor / Virginica
```

---

### Step 2 — Feature Scaling

The training material introduces `StandardScaler`.

Standardization transforms features so that their scale is centered around:

```text
Mean ≈ 0
Variance ≈ 1
```

Conceptually:

$$
z = \frac{x-\mu}{\sigma}
$$

where:

- $x$ = original feature value
- $\mu$ = feature mean
- $\sigma$ = feature standard deviation
- $z$ = standardized value

Scaling is particularly relevant to KNN because KNN relies on distances between observations.

---

### Step 3 — Train-Test Split

The dataset is separated into:

```text
80% → Training Set
20% → Test Set
```

The training material emphasizes randomization/shuffling before splitting to reduce order bias.

```text
Complete Dataset
       │
       ▼
    Shuffle
       │
   ┌───┴────┐
   │        │
  80%      20%
   │        │
Train     Test
   │        │
   ▼        ▼
Learn    Validate
```

---

## 🤖 K-Nearest Neighbors

The selected classification algorithm is **K-Nearest Neighbors (KNN)**.

The supplied training material uses:

```python
KNeighborsClassifier(n_neighbors=5)
```

### Basic idea

KNN follows the proximity principle:

> Similar data points tend to exist close to each other.

For a new data point:

1. Calculate its distance from known training points.
2. Identify the nearest `K` points.
3. Examine their class labels.
4. Assign the majority class.

For the project:

```text
K = 5
```

So the classifier considers the five nearest training observations.

---

## 🧮 Distance Concept

A common distance measure for KNN is Euclidean distance:

$$
d(x,y)=\sqrt{\sum_{i=1}^{n}(x_i-y_i)^2}
$$

The model compares feature-space distances to identify neighboring observations.

Feature scaling is therefore important when features have different numerical ranges.

---

## 💻 Core Implementation

The project material shows the core Scikit-Learn workflow:

```python
model = KNeighborsClassifier(n_neighbors=5)

model.fit(X_train, y_train)

predictions = model.predict(X_test)
```

The three operations are:

```text
Instantiate
    ↓
Fit
    ↓
Predict
```

---

## 🧪 Example Implementation Structure

A complete implementation can follow this structure:

```python
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    classification_report
)

# Load dataset
iris = load_iris()

X = iris.data
y = iris.target

# Scale features
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X_scaled,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# Create model
model = KNeighborsClassifier(
    n_neighbors=5
)

# Train
model.fit(X_train, y_train)

# Predict
predictions = model.predict(X_test)

# Evaluate
accuracy = accuracy_score(y_test, predictions)

print("Accuracy:", accuracy)
print("\nConfusion Matrix:")
print(confusion_matrix(y_test, predictions))

print("\nClassification Report:")
print(classification_report(
    y_test,
    predictions,
    target_names=iris.target_names
))
```

> The training material explicitly shows the `KNeighborsClassifier(n_neighbors=5)`, `.fit(X_train, y_train)` and `.predict(X_test)` workflow. The exact surrounding Python implementation is not reproduced in the supplied material, so the remaining code above is a practical implementation of the documented pipeline.

---

## 📈 Model Evaluation

The training material emphasizes that accuracy alone may not always provide enough information, particularly for imbalanced data.

### 1. Accuracy

$$
Accuracy =
\frac{TP+TN}
{TP+TN+FP+FN}
$$

It measures the proportion of correctly classified observations.

---

### 2. Confusion Matrix

A confusion matrix organizes predictions into:

| | Predicted Positive | Predicted Negative |
|---|---:|---:|
| Actual Positive | TP | FN |
| Actual Negative | FP | TN |

For multi-class classification, the matrix expands to one row/column per class.

The project material identifies the confusion matrix as an important diagnostic tool.

---

### 3. Precision

$$
Precision =
\frac{TP}{TP+FP}
$$

It measures how many predicted positive cases are actually positive.

---

### 4. Recall

$$
Recall =
\frac{TP}{TP+FN}
$$

It measures how many actual positive cases were successfully identified.

---

### 5. F1 Score

The F1 score is the harmonic mean of precision and recall:

$$
F1 =
2\times
\frac{Precision\times Recall}
{Precision+Recall}
$$

The training material specifically highlights the F1 score as an output validation metric.

---

## 🖥️ Sample Terminal Output

An example run can look like:

```text
Iris Classification Model
-------------------------

Model: K-Nearest Neighbors
K: 5
Training samples: 120
Testing samples: 30

Accuracy: <calculated value>

Confusion Matrix:
[[... ... ...]
 [... ... ...]
 [... ... ...]]

Classification Report:
              precision    recall    f1-score
setosa           ...
versicolor       ...
virginica        ...
```

The exact metric values should be generated by running the implementation rather than hard-coded into the README.

---

## 🛠️ Technology Stack

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)

![Scikit Learn](https://img.shields.io/badge/Scikit--Learn-Machine%20Learning-F7931E?logo=scikit-learn&logoColor=white)

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Scikit-Learn | ML algorithms and evaluation |
| Iris Dataset | Classification benchmark |
| StandardScaler | Feature scaling |
| KNN | Classification |
| Confusion Matrix | Prediction diagnosis |
| Precision | Evaluation |
| Recall | Evaluation |
| F1 Score | Evaluation |

---

## 📦 Installation

Install the required dependency:

```bash
pip install scikit-learn
```

If NumPy is not already installed:

```bash
pip install numpy
```

---

## ▶️ Running the Project

Save the implementation as:

```text
classification.py
```

Run:

```bash
python classification.py
```

---

## 📁 Recommended Project Structure

```text
Data-Classification-AI/
│
├── classification.py
├── README.md
└── requirements.txt
```

Recommended `requirements.txt`:

```text
scikit-learn
numpy
```

---

## 🧪 Test Cases

### Test Case 1 — Complete Dataset

```text
Input:
Iris dataset

Expected:
150 samples
3 classes
4 features
```

### Test Case 2 — Training/Test Split

```text
Input:
Iris dataset

Expected:
80% training data
20% testing data
```

### Test Case 3 — KNN Configuration

```text
Algorithm:
K-Nearest Neighbors

K:
5
```

### Test Case 4 — Evaluation

```text
Expected outputs:
- Predictions
- Confusion Matrix
- Precision
- Recall
- F1 Score
```

---

## ⚠️ Limitations

- Iris is a small benchmark dataset.
- The project demonstrates basic supervised learning rather than a production-scale system.
- KNN prediction can become more expensive as the training dataset grows.
- Performance depends on feature quality and preprocessing.
- The selected value `K=5` is fixed in the documented implementation.
- A single train-test split may not fully represent generalization performance.

---

## 🚀 Future Enhancements

The project material encourages experimentation such as comparing different algorithms and testing the model with new data.

Possible extensions:

- Compare KNN with Logistic Regression.
- Compare KNN with Decision Trees.
- Compare KNN with SVM.
- Tune the value of `K`.
- Use cross-validation.
- Perform hyperparameter optimization.
- Add visualization of decision boundaries.
- Add ROC/precision-recall analysis where appropriate.
- Build a Streamlit interface.
- Accept custom flower measurements from the user.
- Save the trained model using `joblib`.
- Build a REST API around the classifier.

---

## 🎓 Learning Outcomes

This project demonstrates:

- Dataset handling
- Feature/target separation
- Feature scaling
- Train-test splitting
- Supervised learning
- KNN classification
- Model fitting
- Prediction
- Confusion matrix interpretation
- Precision
- Recall
- F1 score
- Basic model validation

---

## 📚 Training Reference

This README is grounded in the uploaded **DecodeLabs Artificial Intelligence Project 2** training material. The project goal is to build a basic classification model using a small dataset, split the data into training/testing sets, and apply a simple classification algorithm. fileciteturn2file3

The supplied architecture material identifies the Iris dataset, feature scaling, an 80/20 train-test workflow, KNN, confusion matrix and F1 score. fileciteturn3file1

The implementation slide explicitly shows:

```python
model = KNeighborsClassifier(n_neighbors=5)
model.fit(X_train, y_train)
predictions = model.predict(X_test)
```

fileciteturn5file1

---

## 📄 License

Educational project created as part of the DecodeLabs Artificial Intelligence Industrial Training Kit.

---

## 👩‍💻 Author

**Maheshwari Dilip Rewatkar**

Artificial Intelligence Engineering Student

---

# 3. 🚀 Tech Stack & Career Recommender

A lightweight **NLP-powered content-based recommendation engine** developed as **Project 3 of the DecodeLabs Artificial Intelligence Industrial Training Kit (Batch 2026)**.

The system maps a user's technical skills to relevant technology job roles by converting skill text into numerical vectors using **TF-IDF** and comparing the vectors using **Cosine Similarity**.

The final result is a ranked **Top-3 career recommendation list**.

---

## 📌 Project Objective

The goal of Project 3 is to create a simple recommendation system based on user preferences.

The training specification requires the system to:

- Take user choices or interests as input.
- Match preferences using logic or similarity.
- Display recommended items.

The project is presented as the **personalization phase** and focuses on **pattern alignment** rather than random suggestions.

---

## 🎯 Capstone Objective

The supplied Project 3 material defines the practical assignment as a **Tech Stack Recommender**.

The recommender maps a user's raw skills and career goals to tools, platforms, and job roles. The training material specifically describes using a dataset such as `raw_skills.csv`, with job roles treated as recommendation items. fileciteturn5file0

---

## ✨ Key Features

- 🖥️ Interactive CLI input
- 👤 Accepts three user skills/interests
- 📄 Job-role skill dataset
- 🧠 TF-IDF feature extraction
- 📐 Cosine Similarity
- 🏆 Ranked Top-3 recommendations
- 🧊 Cold-start handling
- 📊 Match percentage output
- 🔍 Explainable content-based filtering
- 📦 Lightweight Python implementation

---

## 🧠 Recommendation Approach

This project uses **content-based filtering**.

The system compares:

```text
User Profile
     ↕
Item / Job Profile
```

rather than depending on behavior from other users.

The training material explicitly contrasts collaborative filtering with content-based filtering and states that Project 3 focuses on content-based filtering, allowing recommendations without a massive historical user-interaction dataset. fileciteturn3file2

---

## 🏗️ System Architecture

```text
                    ┌───────────────────────┐
                    │      User Input       │
                    │  3 Skills / Interests │
                    └───────────┬───────────┘
                                │
                                ▼
                    ┌───────────────────────┐
                    │   Text Normalization  │
                    └───────────┬───────────┘
                                │
                                ▼
             ┌──────────────────────────────────┐
             │          TF-IDF Vectorizer       │
             │                                  │
             │ User Vector ↔ Job Profile Vectors│
             └────────────────┬─────────────────┘
                              │
                              ▼
                    ┌───────────────────────┐
                    │  Cosine Similarity   │
                    └───────────┬───────────┘
                                │
                                ▼
                    ┌───────────────────────┐
                    │     Score Results     │
                    └───────────┬───────────┘
                                │
                                ▼
                    ┌───────────────────────┐
                    │ Sort Descending       │
                    └───────────┬───────────┘
                                │
                                ▼
                    ┌───────────────────────┐
                    │      Top 3 Roles      │
                    └───────────────────────┘
```

The training material describes the recommendation architecture as:

```text
INPUT
  ↓
PROCESS — Similarity Logic
  ↓
OUTPUT — Top-N List
```

fileciteturn3file2

---

## 🔄 Four-Step Ranking Pipeline

The documented recommendation pipeline has four stages:

### 1. Ingestion

Capture the user's profile.

The Project 3 assignment requires a minimum of **three user inputs** for sufficient matching information. fileciteturn5file0

Example:

```text
Python
Cloud Computing
Automation
```

### 2. Scoring

Convert the user profile and item profiles into TF-IDF vectors and calculate Cosine Similarity.

### 3. Sorting

Sort the recommendation candidates in descending order of similarity.

### 4. Filtering

Return only the highest-scoring results.

Example:

```text
Top 3
```

The training material explicitly describes the pipeline as **Ingestion → Scoring → Sorting → Filtering** and explains that filtering produces the Top-N list to reduce choice overload. fileciteturn5file0

---

# 📐 Mathematical Foundation

## TF-IDF

TF-IDF stands for **Term Frequency-Inverse Document Frequency**.

It gives greater importance to terms that are descriptive of an item while reducing the influence of very common terms.

The training material describes:

### Term Frequency

$$
TF(t,d)=
\frac{\text{Count of term }t\text{ in document }d}
{\text{Total terms in document }d}
$$

### Inverse Document Frequency

$$
IDF(t)=
\log
\left(
\frac{\text{Total Documents}}
{\text{Documents containing term }t}
\right)
$$

The combined TF-IDF weight is:

$$
TFIDF(t,d)=TF(t,d)\times IDF(t)
$$

The supplied material explains that the logarithm provides a damping effect for frequently occurring terms. fileciteturn3file2

---

## Cosine Similarity

The system measures the angle between two vectors:

$$
\cos(\theta)
=
\frac{A\cdot B}
{\|A\|\|B\|}
$$

where:

- $A$ = user profile vector
- $B$ = job/item vector
- $A\cdot B$ = dot product
- $\|A\|$ = magnitude of vector $A$
- $\|B\|$ = magnitude of vector $B$

For the non-negative TF-IDF vectors used here, the practical score is generally between:

```text
0 → No detected similarity
1 → Strong / perfect alignment
```

The score can be presented as:

$$
Match\ Percentage = Similarity \times 100
$$

For example:

```text
Similarity = 0.89

Match = 89%
```

The Project 3 material presents Cosine Similarity as the preferred similarity measure because it focuses on vector orientation rather than absolute vector magnitude. fileciteturn5file0

---

# 📊 Dataset

The capstone assignment describes job roles as recommendation items and gives examples such as:

- Data Scientist
- DevOps Engineer
- Backend Developer

The project can use a dataset such as:

```text
raw_skills.csv
```

The user's skill profile and each job role are represented in a shared feature space so that similarity can be calculated.

---

# 💻 Example Implementation

The following implementation matches the documented project approach and the Tech Stack Recommender specification.

```python
import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


data = {
    "Job_Title": [
        "Data Scientist",
        "DevOps Engineer",
        "Backend Developer",
        "Cloud Architect",
        "Machine Learning Engineer",
        "Frontend Developer",
        "Cybersecurity Analyst",
    ],

    "Required_Skills": [
        "Python SQL Machine Learning Data Analysis Statistics Pandas NumPy Deep Learning",

        "AWS Docker Kubernetes CI/CD Automation Linux Cloud Computing Infrastructure Python",

        "Java Python SQL APIs Microservices Node.js Databases System Design",

        "AWS Cloud Computing Architecture Networking Security Infrastructure DevOps Azure",

        "Python Machine Learning TensorFlow PyTorch Deep Learning MLOps Algorithms SQL",

        "JavaScript React HTML CSS Web Design Frontend TypeScript Redux",

        "Network Security Cryptography Linux Cybersecurity Risk Assessment Firewalls Python",
    ],
}


df = pd.DataFrame(data)

tfidf_vectorizer = TfidfVectorizer(
    stop_words="english"
)

tfidf_matrix = tfidf_vectorizer.fit_transform(
    df["Required_Skills"]
)


def get_user_inputs():

    print("=== TECH STACK & CAREER RECOMMENDER ENGINE ===")
    print("Please enter 3 of your top skills/interests:\n")

    skills = []

    for i in range(1, 4):

        skill = input(
            f"Enter Skill {i}: "
        ).strip()

        skills.append(skill)

    return " ".join(skills)


def recommend_tech_stack(user_text, top_n=3):

    user_vector = tfidf_vectorizer.transform(
        [user_text]
    )

    similarity_scores = cosine_similarity(
        user_vector,
        tfidf_matrix
    ).flatten()

    results_df = df.copy()

    results_df["Match_Score"] = similarity_scores

    results_df = results_df.sort_values(
        by="Match_Score",
        ascending=False
    )

    return results_df.head(top_n)


if __name__ == "__main__":

    user_query = get_user_inputs()

    recommendations = recommend_tech_stack(
        user_query,
        top_n=3
    )

    print("\n" + "=" * 45)
    print("      TOP RECOMMENDED CAREER PATHS")
    print("=" * 45)

    cold_start_check = True

    for idx, row in recommendations.iterrows():

        score_pct = row["Match_Score"] * 100

        if row["Match_Score"] > 0:
            cold_start_check = False

        print(f"Role: {row['Job_Title']}")
        print(f"Match Score: {score_pct:.2f}%")
        print(f"Key Skills: {row['Required_Skills']}")
        print("-" * 45)

    if cold_start_check:

        print(
            "\n[Cold Start Warning]: "
            "No exact skill matches found."
        )

        print(
            "Defaulting to Top Trending Tech Paths:"
        )

        print(
            df[
                ["Job_Title", "Required_Skills"]
            ]
            .head(3)
            .to_string(index=False)
        )
```

---

# 🖥️ CLI Usage

Run:

```bash
python recommender.py
```

The application asks for three skills:

```text
=== TECH STACK & CAREER RECOMMENDER ENGINE ===
Please enter 3 of your top skills/interests:

Enter Skill 1: Python
Enter Skill 2: Machine Learning
Enter Skill 3: SQL
```

The program then:

```text
User Skills
    ↓
TF-IDF
    ↓
User Vector
    ↓
Cosine Similarity
    ↓
Job Scores
    ↓
Sort
    ↓
Top 3
```

---

# 📋 Example Output

A representative output format is:

```text
=============================================
      TOP RECOMMENDED CAREER PATHS
=============================================

Role: Machine Learning Engineer
Match Score: XX.XX%
Key Skills: Python Machine Learning TensorFlow
PyTorch Deep Learning MLOps Algorithms SQL
---------------------------------------------

Role: Data Scientist
Match Score: XX.XX%
Key Skills: Python SQL Machine Learning Data Analysis
Statistics Pandas NumPy Deep Learning
---------------------------------------------

Role: Backend Developer
Match Score: XX.XX%
Key Skills: Java Python SQL APIs Microservices
Node.js Databases System Design
---------------------------------------------
```

The exact percentages depend on the input and the TF-IDF representation generated during execution.

---

# 🧊 Cold-Start Problem

A recommendation system may face a cold-start situation when it has insufficient information about a user.

The training material describes user cold starts as situations where a new user has no history and therefore lacks a meaningful profile vector.

For this project, the CLI requires three initial skills to create a useful baseline profile.

The implementation additionally handles a **zero-overlap query** by displaying default career paths.

Example:

```text
Enter Skill 1: Painting
Enter Skill 2: Music
Enter Skill 3: Photography
```

Possible result:

```text
[Cold Start Warning]: No exact skill matches found.
Defaulting to Top Trending Tech Paths:
```

The training material suggests broader cold-start strategies such as:

- Onboarding surveys
- Trending fallbacks
- Metadata inference

fileciteturn5file0

---

# 🧩 Why Content-Based Filtering?

Content-based filtering recommends items based on their attributes.

In this project:

```text
User Skills
     ↕
Job Skills
```

For example:

```text
User:
Python
Machine Learning
SQL

Job:
Machine Learning Engineer
Python
Machine Learning
SQL
MLOps
Deep Learning
```

The overlapping feature vocabulary produces a higher similarity score.

This approach does not require a large historical dataset of other users' ratings or interactions.

---

# 📈 Ranking Example

Suppose the similarity engine produces:

```text
Data Scientist             → 0.82
Machine Learning Engineer  → 0.91
Backend Developer          → 0.35
Cloud Architect            → 0.12
Frontend Developer         → 0.00
```

After sorting:

```text
1. Machine Learning Engineer → 91%
2. Data Scientist            → 82%
3. Backend Developer         → 35%
```

The Top-3 filtering step then returns these three profiles.

---

# 🛠️ Technology Stack

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)

![Pandas](https://img.shields.io/badge/Pandas-Data%20Processing-150458?logo=pandas&logoColor=white)

![Scikit Learn](https://img.shields.io/badge/Scikit--Learn-NLP%20%2F%20ML-F7931E?logo=scikit-learn&logoColor=white)

| Technology | Purpose |
|---|---|
| Python | Core implementation |
| Pandas | Dataset manipulation |
| NumPy | Numerical operations |
| Scikit-Learn | TF-IDF and similarity |
| TF-IDF | Text feature extraction |
| Cosine Similarity | Profile matching |

---

# 📦 Installation

## Prerequisites

Python 3.x.

Verify:

```bash
python --version
```

## Install dependencies

```bash
pip install numpy pandas scikit-learn
```

Or use:

```text
numpy
pandas
scikit-learn
```

in `requirements.txt`.

Then:

```bash
pip install -r requirements.txt
```

---

# 📁 Recommended Project Structure

For the standalone version:

```text
Tech-Stack-Career-Recommender/
│
├── recommender.py
├── README.md
├── requirements.txt
└── .gitignore
```

For the dataset-backed version described in the capstone material:

```text
Tech-Stack-Career-Recommender/
│
├── recommender.py
├── raw_skills.csv
├── README.md
├── requirements.txt
└── .gitignore
```

---

# 🧪 Test Cases

## Test Case 1 — Machine Learning

```text
Python
Machine Learning
SQL
```

Expected strong matches include:

```text
Machine Learning Engineer
Data Scientist
```

---

## Test Case 2 — Cloud / DevOps

```text
AWS
Docker
Kubernetes
```

Expected strong matches include:

```text
DevOps Engineer
Cloud Architect
```

---

## Test Case 3 — Backend

```text
Java
Python
SQL
```

Expected strong matches include:

```text
Backend Developer
Data Scientist
Machine Learning Engineer
```

---

## Test Case 4 — Frontend

```text
JavaScript
React
HTML
```

Expected:

```text
Frontend Developer
```

---

## Test Case 5 — Cybersecurity

```text
Linux
Cybersecurity
Cryptography
```

Expected:

```text
Cybersecurity Analyst
```

---

## Test Case 6 — Unknown Skills

```text
Painting
Music
Photography
```

Expected behavior:

```text
Cold Start Warning
Default Recommendations
```

---

# ⚠️ Limitations

### 1. Vocabulary Dependence

TF-IDF primarily operates on the vocabulary represented in the dataset.

For example:

```text
Machine Learning
```

and:

```text
ML
```

may not be treated as identical without preprocessing.

### 2. No Deep Semantic Understanding

The system does not inherently understand synonyms or contextual meaning.

### 3. Static Job Profiles

A small hardcoded dataset limits the number of available career recommendations.

### 4. No User History

The current system does not learn from previous user interactions.

### 5. No Real-Time Job Market Data

Current job availability, salary, location, and demand are not part of the basic implementation.

---

# 🚀 Future Enhancements

## 1. REST API

Expose the recommendation engine through FastAPI:

```http
POST /recommend
```

Example:

```json
{
  "skills": [
    "Python",
    "Machine Learning",
    "SQL"
  ]
}
```

---

## 2. CSV / Database Connectivity

Move job-role information into:

```text
CSV
```

or:

```text
MySQL / PostgreSQL / MongoDB
```

This would allow profiles to be updated without changing Python source code.

---

## 3. Dynamic Skill Weighting

Allow important skills to contribute more strongly to the recommendation.

Example:

```text
Machine Learning → Weight 1.5
Python           → Weight 1.2
SQL              → Weight 1.0
```

---

## 4. Semantic Embeddings

A future version could replace or complement TF-IDF with semantic embeddings.

This would improve matching between related terms and phrases.

---

## 5. Skill Gap Analysis

After identifying a career, the system could compare the user's existing skills with the role's requirements.

Example:

```text
Recommended Role:
Machine Learning Engineer

Existing:
✓ Python
✓ SQL

Missing:
✗ Deep Learning
✗ PyTorch
✗ TensorFlow
✗ MLOps
```

---

## 6. Learning Roadmap

Generate a structured roadmap:

```text
Python
   ↓
Statistics
   ↓
Machine Learning
   ↓
Deep Learning
   ↓
TensorFlow / PyTorch
   ↓
MLOps
```

---

## 7. Larger Job Dataset

Expand the dataset with:

- Job title
- Required skills
- Preferred skills
- Experience
- Location
- Salary
- Industry
- Technology stack

---

## 8. Hybrid Recommendation System

Combine:

```text
Content-Based Filtering
        +
User History
        +
Semantic Embeddings
        +
Skill Weighting
        +
Job Market Trends
```

---

## 9. Web Dashboard

Build a Streamlit or React interface showing:

- Match percentage
- Recommended roles
- Skill overlap
- Missing skills
- Career comparison
- Learning roadmap

---

# 📊 Computational Overview

Let:

- $N$ = number of job profiles
- $V$ = vocabulary size

The system:

```text
1. Builds TF-IDF vectors
2. Generates one vector for the user
3. Compares user vector against each job vector
4. Sorts similarity scores
5. Returns Top-N
```

For a small dataset, the computation is lightweight and suitable for local execution.

---

# 🎓 Learning Outcomes

This project demonstrates:

- Recommendation-system fundamentals
- Content-based filtering
- Feature extraction
- TF-IDF
- Vector representation
- Cosine Similarity
- Ranking
- Top-N filtering
- Cold-start concepts
- User-profile modeling
- Explainable recommendation logic

---

# 📚 Training Reference

This README is based on the uploaded **DecodeLabs Artificial Intelligence Project 3** training material. The project specification identifies the goal as creating a recommendation system based on user preferences, taking user choices/interests, matching them through logic or similarity, and displaying recommended items. fileciteturn2file0

The capstone assignment specifically describes the **Tech Stack Recommender**, where user skills and career goals are mapped to tools, platforms and job roles using a dataset such as `raw_skills.csv`. fileciteturn5file0

The supplied implementation workflow uses three user inputs, TF-IDF weighting, Cosine Similarity against job-role vectors, and Top-3 career-path filtering. fileciteturn5file0

---

## 📄 License

Educational project created as part of the DecodeLabs Artificial Intelligence Industrial Training Kit.

---

## 👩‍💻 Author

**Maheshwari Dilip Rewatkar**

Artificial Intelligence Engineering Student

---

# 🎓 Overall Learning Outcomes

After completing the three projects, the following AI concepts are covered:

- Rule-based artificial intelligence
- Conditional decision-making
- Control flow and loops
- Input sanitization
- Dictionary-based knowledge bases
- Supervised machine learning
- Dataset preparation
- Feature scaling
- Train-test splitting
- K-Nearest Neighbors classification
- Confusion matrix
- Precision, recall and F1 score
- Content-based recommendation
- TF-IDF feature extraction
- Vector representation
- Cosine Similarity
- Ranking and Top-N filtering
- Cold-start concepts
- User-profile modeling
- Explainable AI/recommendation logic

---

# 🛠️ Combined Technology Stack

| Technology | Used For |
|---|---|
| Python | All three projects |
| Scikit-Learn | Classification and recommendation |
| Pandas | Dataset processing |
| NumPy | Numerical operations |
| TF-IDF | Text feature extraction |
| Cosine Similarity | Recommendation matching |
| KNN | Classification |
| StandardScaler | Feature scaling |

---

# 📁 Suggested Repository Structure

If all three projects are maintained in a single repository:

```text
DecodeLabs-AI-Projects/
│
├── Project-1-Rule-Based-AI-Chatbot/
│   ├── chatbot.py
│   └── README.md
│
├── Project-2-Data-Classification/
│   ├── classification.py
│   └── README.md
│
├── Project-3-Tech-Stack-Career-Recommender/
│   ├── recommender.py
│   ├── raw_skills.csv
│   └── README.md
│
└── README.md
```

This combined README can be placed directly in the **root directory** of the GitHub repository.

---

# 👩‍💻 Author

**Maheshwari Dilip Rewatkar**

Artificial Intelligence Engineering Student

---

# 📚 Training Reference

This combined README is based on the uploaded DecodeLabs Artificial Intelligence project materials. Project 1 covers the Rule-Based AI Chatbot, Project 2 covers the classification workflow using the Iris dataset and KNN, and Project 3 covers the recommendation-system workflow and Tech Stack Recommender capstone. 
