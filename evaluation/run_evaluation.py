import sys
import os
import time

# Allow importing from the parent folder (main project files)
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from skill_extractor import extract_skills_nlp
from matcher import compute_tfidf_match
from semantic_matcher import compute_semantic_match
from evaluation.test_pairs import TEST_PAIRS


def calculate_recall_at_k(predicted_skills, ground_truth_skills, k=5):
    """
    Recall@K: of the top-K predicted matched skills,
    what fraction of the actual ground-truth skills were captured?
    """
    top_k_predicted = set(predicted_skills[:k])
    ground_truth = set(ground_truth_skills)

    if not ground_truth:
        return 0.0

    hits = len(top_k_predicted & ground_truth)
    recall = hits / len(ground_truth)
    return round(recall, 3)


def calculate_accuracy(predicted_skills, ground_truth_skills):
    """
    Simple accuracy: fraction of ground-truth skills correctly found.
    """
    predicted = set(predicted_skills)
    ground_truth = set(ground_truth_skills)

    if not ground_truth:
        return 0.0

    correct = len(predicted & ground_truth)
    accuracy = correct / len(ground_truth)
    return round(accuracy, 3)


def run_evaluation():
    print("=" * 70)
    print("SkillBridge Comparative Evaluation: TF-IDF vs Semantic Matching")
    print("=" * 70)

    tfidf_accuracies = []
    semantic_scores = []
    tfidf_times = []
    semantic_times = []

    for pair in TEST_PAIRS:
        resume_text = pair["resume_text"]
        jd_text = pair["jd_text"]
        ground_truth = pair["ground_truth_matched_skills"]

        # Skill extraction (used for accuracy/recall measurement)
        resume_skills = extract_skills_nlp(resume_text)
        jd_skills = extract_skills_nlp(jd_text)
        matched_skills = sorted(set(resume_skills) & set(jd_skills))

        accuracy = calculate_accuracy(matched_skills, ground_truth)
        recall_at_5 = calculate_recall_at_k(matched_skills, ground_truth, k=5)

        # TF-IDF timing
        start = time.time()
        tfidf_result = compute_tfidf_match(resume_text, jd_text)
        tfidf_time_ms = round((time.time() - start) * 1000, 2)

        # Semantic timing
        start = time.time()
        semantic_result = compute_semantic_match(resume_text, jd_text)
        semantic_time_ms = round((time.time() - start) * 1000, 2)

        tfidf_accuracies.append(accuracy)
        semantic_scores.append(semantic_result["match_score_percent"])
        tfidf_times.append(tfidf_time_ms)
        semantic_times.append(semantic_time_ms)

        print(f"\nPair #{pair['id']}")
        print(f"  Matched skills found: {matched_skills}")
        print(f"  Ground truth:         {ground_truth}")
        print(f"  Accuracy: {accuracy}   Recall@5: {recall_at_5}")
        print(f"  TF-IDF score: {tfidf_result['match_score_percent']}%  ({tfidf_time_ms} ms)")
        print(f"  Semantic score: {semantic_result['match_score_percent']}%  ({semantic_time_ms} ms)")

    print("\n" + "=" * 70)
    print("SUMMARY")
    print("=" * 70)
    print(f"Average skill-matching accuracy:  {round(sum(tfidf_accuracies)/len(tfidf_accuracies), 3)}")
    print(f"Average TF-IDF match score:        {round(sum(semantic_scores)/len(semantic_scores), 2)}%")
    print(f"Average TF-IDF response time:       {round(sum(tfidf_times)/len(tfidf_times), 2)} ms")
    print(f"Average Semantic response time:     {round(sum(semantic_times)/len(semantic_times), 2)} ms")
    print("=" * 70)


if __name__ == "__main__":
    run_evaluation()