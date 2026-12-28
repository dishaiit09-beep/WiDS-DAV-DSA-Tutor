"""Reproduce retrieval tables. Optional --onnx points at MiniLM's tokenizer.json and model.onnx."""
import _path
import argparse
import json
from tutor import config
from tutor.corpus import load_corpus, load_questions
from tutor.eval.retrieval_metrics import evaluate_retriever
from tutor.retrieval.bm25 import BM25Retriever
from tutor.retrieval.dense import DenseRetriever, HybridRetriever, SentenceTransformerEncoder


def run(folder):
    questions = load_questions()
    chunks = load_corpus()
    lexical = BM25Retriever(chunks)
    fixed = BM25Retriever(load_corpus(config.DATA_DIR / "fixed.jsonl"))
    grid = []
    for k1 in (0.9, 1.2, 1.5, 2.0):
        for b in (0.3, 0.5, 0.75, 1.0):
            result = evaluate_retriever(BM25Retriever(chunks, k1, b), questions)
            grid.append([k1, b, result["summary"]["recall@5"]])
    if folder:
        from minilm_onnx import MiniLM
        encoder = MiniLM(folder)
    else:
        encoder = SentenceTransformerEncoder(config.EMBED_MODEL)
    dense = DenseRetriever(chunks, encoder, config.EMB_CACHE_DIR, config.EMBED_QUERY_PREFIX)
    methods = {"Fixed BM25": fixed, "Heading BM25": lexical, "MiniLM": dense,
               "Hybrid": HybridRetriever(lexical, dense)}
    results = {"grid": grid}
    for group, qs in [("all", questions), ("mine", [q for q in questions if q["author"] == "dishaiit09-beep"])]:
        results[group] = {key: evaluate_retriever(method, qs) for key, method in methods.items()}
    config.OUTPUT_DIR.mkdir(exist_ok=True)
    (config.OUTPUT_DIR / "retrieval.json").write_text(json.dumps(results, indent=2), encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--onnx")
    run(parser.parse_args().onnx)
