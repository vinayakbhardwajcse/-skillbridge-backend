import spacy
import json
from spacy.matcher import PhraseMatcher

# Load the spaCy English model once
nlp = spacy.load("en_core_web_sm")

# Load skills list
with open("skills/skills_list.json") as f:
    SKILLS_LIST = json.load(f)

# Build spaCy's phrase matcher for multi-word skills (e.g. "spring boot")
matcher = PhraseMatcher(nlp.vocab, attr="LOWER")
patterns = [nlp.make_doc(skill) for skill in SKILLS_LIST]
matcher.add("SKILLS", patterns)


def extract_skills_nlp(text: str) -> list[str]:
    """
    Uses spaCy's phrase matching to find skills in text,
    more robust than simple substring search because it
    respects word boundaries (won't match 'c' inside 'science').
    """
    doc = nlp(text)
    matches = matcher(doc)

    found_skills = set()
    for match_id, start, end in matches:
        span = doc[start:end]
        found_skills.add(span.text.lower())

    return sorted(found_skills)