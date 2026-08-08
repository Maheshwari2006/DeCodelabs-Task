import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# =====================================================================
# 1. DATASET DEFINITION (Simulating raw_skills.csv / Job Roles)
# =====================================================================
# Sample job roles data with associated key skills and descriptions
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

# Load into a Pandas DataFrame
df = pd.DataFrame(data)

# =====================================================================
# 2. FEATURE EXTRACTION & VECTORIZATION (TF-IDF)
# =====================================================================
# Initialize TF-IDF Vectorizer to convert skills text into numerical vectors
tfidf_vectorizer = TfidfVectorizer(stop_words="english")

# Fit and transform the dataset skill profiles into TF-IDF matrix
tfidf_matrix = tfidf_vectorizer.fit_transform(df["Required_Skills"])

# =====================================================================
# 3. USER INPUT (INGESTION PHASE)
# =====================================================================
def get_user_inputs():
    """Captures 3 skill inputs from the user to ensure sufficient data density."""
    print("=== TECH STACK & CAREER RECOMMENDER ENGINE ===")
    print("Please enter 3 of your top skills/interests:\n")

    skills = []
    for i in range(1, 4):
        skill = input(f"Enter Skill {i}: ").strip()
        skills.append(skill)

    # Combine inputs into a single search string
    user_profile_text = " ".join(skills)
    return user_profile_text

# =====================================================================
# 4. RECOMMENDATION PIPELINE (SCORING, SORTING, FILTERING)
# =====================================================================
def recommend_tech_stack(user_text, top_n=3):
    # Step 1: Transform user input into the shared TF-IDF vector space
    user_vector = tfidf_vectorizer.transform([user_text])

    # Step 2: Scoring - Compute Cosine Similarity between user vector and job role vectors
    similarity_scores = cosine_similarity(user_vector, tfidf_matrix).flatten()

    # Create a working copy of DataFrame with similarity scores
    results_df = df.copy()
    results_df["Match_Score"] = similarity_scores

    # Step 3: Sorting - Organize by similarity score in descending order
    results_df = results_df.sort_values(by="Match_Score", ascending=False)

    # Step 4: Filtering - Truncate output to return Top-N list
    top_recommendations = results_df.head(top_n)

    return top_recommendations

# =====================================================================
# 5. EXECUTION & OUTPUT DISPLAY
# =====================================================================
if __name__ == "__main__":
    # Ingestion
    user_query = get_user_inputs()

    # Processing through pipeline
    recommendations = recommend_tech_stack(user_query, top_n=3)

    # Output Top-N List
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

    # User Cold Start Fallback Handling
    if cold_start_check:
        print("\n[Cold Start Warning]: No exact skill matches found.")
        print("Defaulting to Top Trending Tech Paths:")
        print(df[["Job_Title", "Required_Skills"]].head(3).to_string(index=False))
        