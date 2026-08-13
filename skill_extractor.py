import spacy
import json
from spacy.matcher import PhraseMatcher

nlp = spacy.load("en_core_web_sm")

with open("skills/skills_list.json") as f:
    SKILLS_LIST = json.load(f)

matcher = PhraseMatcher(nlp.vocab, attr="LOWER")
patterns = [nlp.make_doc(skill) for skill in SKILLS_LIST]
matcher.add("SKILLS", patterns)


def extract_skills_nlp(text: str) -> list[str]:
    doc = nlp(text)
    matches = matcher(doc)

    found_skills = set()
    for match_id, start, end in matches:
        span = doc[start:end]
        found_skills.add(span.text.lower())

    return sorted(found_skills)