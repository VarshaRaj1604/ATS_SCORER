from typing import List, Dict
import numpy as np
import spacy
from sentence_transformers import SentenceTransformer

from backend.utils.matching import fuzzy_match_keywords, normalize_skill


def calculate_semantic_similarity(
    resume_text: str, jd_text: str, embedder: SentenceTransformer
) -> float:
    resume_emb = embedder.encode(resume_text[:5000], convert_to_tensor=False)
    jd_emb = embedder.encode(jd_text[:5000], convert_to_tensor=False)

    similarity = np.dot(resume_emb, jd_emb) / (
        np.linalg.norm(resume_emb) * np.linalg.norm(jd_emb) + 1e-10
    )
    return float(np.clip(similarity, 0.0, 1.0))


def classify_jd_skills(
    resume_skills: List[str],
    jd_skills: List[str],
    embedder: SentenceTransformer,
    related_threshold: float = 0.85,
) -> Dict:
    """
    Classify JD skills into exact, alias, related and missing categories.

    Related skills are suggestions only. They are not treated as confirmed
    matches and do not receive automatic ATS keyword credit.
    """

    exact_matches = []
    alias_matches = []
    related_matches = []
    missing_skills = []

    resume_items = list(dict.fromkeys(
        s.strip() for s in resume_skills if isinstance(s, str) and s.strip()
    ))

    jd_items = list(dict.fromkeys(
        s.strip() for s in jd_skills if isinstance(s, str) and s.strip()
    ))

    resume_raw = {s.lower(): s for s in resume_items}
    resume_canonical = {}

    for skill in resume_items:
        canonical = normalize_skill(skill)
        resume_canonical.setdefault(canonical, skill)

    unmatched = []

    for jd_skill in jd_items:
        jd_raw = jd_skill.lower()
        jd_canonical = normalize_skill(jd_skill)

        # 1. Exact match
        if jd_raw in resume_raw:
            exact_matches.append({
                "jd_skill": jd_skill,
                "resume_skill": resume_raw[jd_raw]
            })
            continue

        # 2. Alias match
        if jd_canonical in resume_canonical:
            alias_matches.append({
                "jd_skill": jd_skill,
                "resume_skill": resume_canonical[jd_canonical]
            })
            continue

        unmatched.append(jd_skill)

    # 3. Semantic similarity for unmatched skills
    if resume_items and unmatched:
        resume_embeddings = embedder.encode(
            resume_items,
            convert_to_numpy=True,
            normalize_embeddings=True
        )

        jd_embeddings = embedder.encode(
            unmatched,
            convert_to_numpy=True,
            normalize_embeddings=True
        )

        similarities = np.matmul(jd_embeddings, resume_embeddings.T)

        for index, jd_skill in enumerate(unmatched):
            best_index = int(np.argmax(similarities[index]))
            best_score = float(similarities[index][best_index])

            if best_score >= related_threshold:
                related_matches.append({
                    "jd_skill": jd_skill,
                    "related_resume_skill": resume_items[best_index],
                    "similarity": round(best_score * 100, 1)
                })
            else:
                missing_skills.append(jd_skill)

    else:
        missing_skills.extend(unmatched)

    return {
        "exact_matches": exact_matches,
        "alias_matches": alias_matches,
        "related_matches": related_matches,
        "missing_skills": missing_skills,
    }


def identify_matched_keywords(
    resume_keywords: List[str], jd_keywords: List[str]
) -> List[str]:
    result = fuzzy_match_keywords(resume_keywords, jd_keywords, threshold=95)
    return result["matched"]


def identify_missing_keywords(
    resume_keywords: List[str], jd_keywords: List[str], top_n: int = 15
) -> List[str]:
    result = fuzzy_match_keywords(resume_keywords, jd_keywords, threshold=95)
    return result["missing"][:top_n]


def analyze_skills_gap(
    resume_skills: List[str], jd_text: str, nlp: spacy.Language
) -> List[str]:
    doc = nlp(jd_text[:5000])
    jd_skills = set()

    for ent in doc.ents:
        if ent.label_ in ["PRODUCT", "ORG", "LANGUAGE"]:
            jd_skills.add(ent.text.lower())

    for chunk in doc.noun_chunks:
        ct = chunk.text.lower().strip()
        if 1 <= len(ct.split()) <= 4:
            jd_skills.add(ct)

    resume_normalized = {normalize_skill(s) for s in resume_skills}

    gap = []

    for jd_skill in jd_skills:
        jd_norm = normalize_skill(jd_skill)

        if jd_norm in resume_normalized:
            continue

        gap.append(jd_skill)

    return sorted(gap)[:20]


def calculate_match_percentage(
    resume_keywords: List[str],
    jd_keywords: List[str],
    semantic_similarity: float,
) -> float:
    if not jd_keywords:
        return 0.0

    matched = identify_matched_keywords(resume_keywords, jd_keywords)
    keyword_overlap = len(matched) / len(jd_keywords)

    match_pct = (keyword_overlap * 0.6 + semantic_similarity * 0.4) * 100

    return float(np.clip(match_pct, 0.0, 100.0))


def compare_resume_with_jd(
    resume_text: str,
    resume_keywords: List[str],
    resume_skills: List[str],
    jd_text: str,
    jd_keywords: List[str],
    jd_skills: List[str],
    embedder: SentenceTransformer,
    nlp: spacy.Language,
) -> Dict:

    semantic_similarity = calculate_semantic_similarity(
        resume_text, jd_text, embedder
    )

    matched_keywords = identify_matched_keywords(
        resume_keywords, jd_keywords
    )

    missing_keywords = identify_missing_keywords(
        resume_keywords, jd_keywords
    )

    resume_skill_evidence = list(dict.fromkeys(
        (resume_skills or []) + (resume_keywords or [])
    ))

    skill_classification = classify_jd_skills(
        resume_skill_evidence, jd_skills, embedder
    )

    skills_gap = skill_classification["missing_skills"][:20]

    match_percentage = calculate_match_percentage(
        resume_keywords, jd_keywords, semantic_similarity
    )

    return {
        "match_percentage": match_percentage,
        "semantic_similarity": semantic_similarity,
        "matched_keywords": matched_keywords,
        "missing_keywords": missing_keywords,
        "skills_gap": skills_gap,
        "exact_matches": skill_classification["exact_matches"],
        "alias_matches": skill_classification["alias_matches"],
        "related_matches": skill_classification["related_matches"],
        "missing_skills": skill_classification["missing_skills"],
    }