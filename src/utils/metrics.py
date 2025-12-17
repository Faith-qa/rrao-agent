from sentence_transformers import SentenceTransformer, util
import difflib

model = SentenceTransformer('all-MiniLM-L6-v2')

def compute_ats_score(original_resume: str, rewritten: str, jd: str) -> int:
    """Cosine similarity for keyword match."""
    jd_emb = model.encode(jd)
    rew_emb = model.encode(rewritten)
    score = util.cos_sim(jd_emb, rew_emb)[0][0] * 100
    return int(score)

def diff_texts(original: str, rewritten: str) -> list:
    differ = difflib.Differ()
    return list(differ.compare(original.splitlines(), rewritten.splitlines()))