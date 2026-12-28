"""Change only the system instruction for the first benchmark question."""
import _path
import sys
from local_comparison import LocalClient
from tutor import config, llm, rag
from tutor.corpus import load_corpus, load_questions
from tutor.retrieval.bm25 import BM25Retriever

if __name__ == "__main__":
    config.LLM_MODEL = "qwen2.5-0.5b-instruct-q4_k_m"
    llm._client = LocalClient(sys.argv[1])
    question = next(q["question"] for q in load_questions() if q["id"] == "dishaiit09-beep-01")
    chunks = [c for c, _ in BM25Retriever(load_corpus()).search(question, 2)]
    messages = rag.build_messages(question, chunks)
    messages[0]["content"] = (
        "Answer in one sentence based on the sources. Start with the source label "
        "in brackets, for example [S1]. If no source answers the question, say Unknown."
    )
    print(llm.chat(messages))
