"""Week 1 local experiment. Run with a Qwen2.5 Instruct GGUF file."""
import _path
import argparse
import json
from pathlib import Path
from types import SimpleNamespace
from llama_cpp import Llama
from tutor import config, llm, rag
from tutor.corpus import load_corpus, load_questions
from tutor.retrieval.bm25 import BM25Retriever


class LocalClient:
    def __init__(self, path):
        self.engine = Llama(model_path=path, n_ctx=4096, n_threads=5, n_threads_batch=5,
                            verbose=False, chat_format="chatml", seed=42)
        self.chat = SimpleNamespace(completions=SimpleNamespace(create=self.create))

    def create(self, **kwargs):
        kwargs.pop("model")
        kwargs["max_tokens"] = min(kwargs["max_tokens"], 96)
        result = self.engine.create_chat_completion(**kwargs)
        msg = SimpleNamespace(content=result["choices"][0]["message"]["content"])
        return SimpleNamespace(choices=[SimpleNamespace(message=msg)],
                               usage=SimpleNamespace(**result["usage"]))


def run(path):
    config.LLM_MODEL = Path(path).name
    llm._client = LocalClient(path)
    index = BM25Retriever(load_corpus())
    questions = [q for q in load_questions() if q["author"] == "dishaiit09-beep"]
    extras = ["What is the capital of Iceland?", "How do I center a div with CSS?",
              "What is the chemical formula of water?", "How do I tune a guitar?",
              "Who wrote Pride and Prejudice?"]
    config.OUTPUT_DIR.mkdir(exist_ok=True)
    with (config.OUTPUT_DIR / "local_run.jsonl").open("w", encoding="utf8") as out:
        def save(row):
            print(json.dumps(dict(row, usage=llm.LOG[-1])), file=out, flush=True)

        for q in questions:
            save(rag.answer_without_rag(q["question"]))
            save(rag.answer_with_rag(q["question"], index, k=2))
        for question in extras:
            save(rag.answer_with_rag(question, index, k=2))
        for question in ["What is Lyndon factorization?", "What does a sqrt tree do?"]:
            save(rag.answer_without_rag(question))
        for style in ["Teach a beginner using one example.", "You are a pirate."]:
            save(dict(style=style, answer=llm.ask("Explain two pointers", system=style)))
        for temp in (0.0, 1.0):
            for _ in range(3):
                answer = llm.chat([{"role": "user", "content": "Explain a stack in one sentence."}],
                                  temperature=temp)
                save(dict(temp=temp, answer=answer))
    llm.summary()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("model")
    run(parser.parse_args().model)
