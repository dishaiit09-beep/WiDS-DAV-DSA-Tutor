"""CPU alternative for the Week 1 experiment. Pass a local MiniLM export directory."""
from pathlib import Path
import numpy as np


class MiniLM:
    model_name = "sentence-transformers/all-MiniLM-L6-v2-onnx-256"

    def __init__(self, folder):
        import onnxruntime as ort
        from tokenizers import Tokenizer

        self.tokenizer = Tokenizer.from_file(str(Path(folder) / "tokenizer.json"))
        self.tokenizer.enable_truncation(max_length=256)
        self.tokenizer.enable_padding()
        options = ort.SessionOptions()
        options.intra_op_num_threads = 4
        self.model = ort.InferenceSession(str(Path(folder) / "model.onnx"), options,
                                          providers=["CPUExecutionProvider"])

    def encode(self, texts, batch_size=16, show_progress=False):
        vectors = []
        for i in range(0, len(texts), batch_size):
            batch = self.tokenizer.encode_batch(texts[i:i + batch_size])
            ids = np.array([row.ids for row in batch], dtype=np.int64)
            mask = np.array([row.attention_mask for row in batch], dtype=np.int64)
            hidden = self.model.run(None, dict(input_ids=ids, attention_mask=mask,
                                                token_type_ids=np.zeros_like(ids)))[0]
            weights = mask[:, :, None].astype(np.float32)
            vectors.append((hidden * weights).sum(1) / weights.sum(1))
        return np.vstack(vectors)
