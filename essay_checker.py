import spacy
import language_tool_python
import textstat
import numpy as np

nlp = spacy.load("en_core_web_sm")
tool = language_tool_python.LanguageTool('en-US')

def grammar_score(text):
    matches = tool.check(text)
    error_count = len(matches)
    words = len(text.split())
    return round(max(0, 10 - (error_count / max(words,1)) * 100), 2)

def readability_score(text):
    try:
        return round(min(10, max(0, textstat.flesch_reading_ease(text)/10)), 2)
    except:
        return 0

def vocabulary_score(text):
    doc = nlp(text)
    words = [t.text.lower() for t in doc if t.is_alpha]
    if not words:
        return 0
    richness = len(set(words)) / len(words)
    return round(min(10, richness * 15), 2)

def structure_score(text):
    doc = nlp(text)
    sents = list(doc.sents)
    if len(sents) < 2:
        return 3
    avg_len = np.mean([len(s.text.split()) for s in sents])
    return 9 if avg_len > 15 else 7 if avg_len > 8 else 4

def relevance_score(text, topic):
    return round(nlp(text).similarity(nlp(topic)) * 10, 2)

def evaluate(text, topic=""):
    scores = {
        "Grammar": grammar_score(text),
        "Readability": readability_score(text),
        "Vocabulary": vocabulary_score(text),
        "Structure": structure_score(text),
    }
    if topic:
        scores["Relevance"] = relevance_score(text, topic)
    overall = round(sum(scores.values()) / len(scores), 2)
    return scores, overall

def feedback(scores):
    comments = []
    if scores["Grammar"] < 6: comments.append("Improve grammar accuracy.")
    if scores["Vocabulary"] < 6: comments.append("Use richer vocabulary.")
    if scores["Structure"] < 6: comments.append("Improve sentence flow.")
    if "Relevance" in scores and scores["Relevance"] < 6:
        comments.append("Stay focused on the topic.")
    if not comments:
        comments.append("Good quality writing.")
    return comments

if __name__ == "__main__":
    print("\n=== AI ESSAY CHECKER ===\n")
    topic = input("Enter topic (optional): ")
    print("\nEnter essay (type END on new line):\n")
    lines = []
    while True:
        line = input()
        if line.strip().upper() == "END":
            break
        lines.append(line)
    text = " ".join(lines)
    scores, overall = evaluate(text, topic)
    print("\n--- SCORES ---")
    for k, v in scores.items():
        print(f"{k}: {v}/10")
    print(f"\nOverall Score: {overall}/10")
    print("\nFeedback:")
    for c in feedback(scores):
        print("-", c)
