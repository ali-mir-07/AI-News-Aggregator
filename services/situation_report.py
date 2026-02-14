from collections import Counter

def generate_situation_summary(summaries):
    combined = " ".join(summaries)

    keywords = combined.lower().split()
    common = Counter(keywords).most_common(10)

    overview = (
        "Overall Situation Summary:\n"
        "The news coverage during this period highlights key trends such as "
        + ", ".join([k[0] for k in common[:5]])
        + ". These themes dominate the reporting across multiple sources."
    )

    return overview
