# Reproducing Week 1

Use the fork's root directory and Python 3.12. Install the supplied requirements in a virtual environment. Copy .env.example to .env and configure one provider. Keep credentials out of Git. The hosted Groq configuration and local comparison are separate options.

## Data and tests

```sh
python -m pip install -r setup/requirements.txt
python scripts/fetch_corpus.py
python scripts/build_corpus.py
python scripts/build_corpus.py --fixed --out data/fixed.jsonl
python benchmark/validate.py
python -m pytest tests/week1
```

The source is [CP-Algorithms](https://github.com/cp-algorithms/cp-algorithms/tree/9392ad98aabadd2bc2feab65b91881918dfe560e/src), CC BY-SA 4.0. Article paths and chunk IDs in the comparisons refer to that snapshot.

## Search

For the standard sentence-transformers backend, run `python scripts/week1_results.py`. To repeat the report's ONNX run, put [tokenizer.json](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2/blob/main/tokenizer.json) and [model.onnx](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2/blob/main/onnx/model.onnx) together in data/minilm. The encoder truncates at 256 tokens and averages hidden states over non-padding tokens.

```sh
python -m pip install onnxruntime tokenizers
python scripts/week1_results.py --onnx data/minilm
```

The output is outputs/retrieval.json. Results depend on which benchmark files are present. This run used mentors.jsonl and dishaiit09-beep.jsonl only.

## Answers

For the local run, install llama-cpp-python 0.3.16 and download [Qwen2.5-0.5B-Instruct Q4_K_M](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/blob/main/qwen2.5-0.5b-instruct-q4_k_m.gguf) as data/q.gguf. The script calls llama.cpp directly with ChatML, seed 42, a 4096-token context and a 96-token output cap. It records the raw answers in outputs/local_run.jsonl. The cap can cut answers short. Compare the returned text with the reference and inspect cited chunks before accepting it.

```sh
python -m pip install "llama-cpp-python[server]==0.3.16"
python scripts/local_comparison.py data/q.gguf
python scripts/prompt_check.py data/q.gguf
```

The separate API smoke test used the same model served locally. In a separate terminal run

```sh
python -m llama_cpp.server --model data/q.gguf --model_alias qwen2.5-0.5b-instruct-q4_k_m --chat_format chatml --host 127.0.0.1 --port 8991
```

Set LLM_BASE_URL to http://localhost:8991/v1 and LLM_MODEL to qwen2.5-0.5b-instruct-q4_k_m in .env for that test. Run `python setup/verify_setup.py --llm`. The local test returned pong.

To try the configured provider with the course defaults (five chunks), run `python scripts/compare_baseline.py --only dishaiit09-beep --retriever bm25`. This overwrites outputs/baseline_vs_rag.md. Save any existing verdicts before rerunning. The local report uses two chunks per question, so this is a separate experiment.
