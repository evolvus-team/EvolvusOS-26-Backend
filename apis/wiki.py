# Wikipedia API


# Wikipedia Integration
import wikipediaapi
wiki = wikipediaapi.Wikipedia(
    user_agent="EvolvusOS-26 (evolvusos@gmail.com)",
    language = "en"
)


# TextRank
from sumy.parsers.plaintext import PlaintextParser
from sumy.nlp.tokenizers import Tokenizer
from sumy.summarizers.text_rank import TextRankSummarizer
import nltk


# Allowlist Moderation
from moderation.categories import category_check

        
def get_wiki(topic, sentences=3):
    page = wiki.page(topic)

    if not page.exists():
        return None

    if is_disambiguation(page):
        return "Disambiguation page. Please provide a more specific topic."

    if not category_check(page):
        return "Flagged"

    text = page.summary

    try:
        parser = PlaintextParser.from_string(text, Tokenizer("english"))
        summarizer = TextRankSummarizer()

        summary = ""

        for sentence in summarizer(parser.document, sentences):
            summary += str(sentence) + " "

        return summary.strip()

    except Exception:
        return text

def is_disambiguation(page):
    for category in page.categories:
        if "disambiguation" in category.lower():
            return True

    return False
