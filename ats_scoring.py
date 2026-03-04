import re

def extract_keywords(text):

    words = re.findall(r'\b[A-Za-z]+\b', text.lower())

    return set(words)


def keyword_match(resume, job_desc):

    resume_words = extract_keywords(resume)
    job_words = extract_keywords(job_desc)

    matched = resume_words.intersection(job_words)

    score = len(matched) / len(job_words) * 100

    return round(score,2), list(matched)