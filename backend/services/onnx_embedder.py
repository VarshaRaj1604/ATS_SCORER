from pathlib import Path
import numpy as np
import onnxruntime as ort
from transformers import AutoTokenizer


class ONNXEmbedder:
    def __init__(self, model_path, max_length=256):
        model_path = Path(model_path)
        self.tokenizer = AutoTokenizer.from_pretrained(str(model_path))
        self.session = ort.InferenceSession(
            str(model_path / "model.onnx"),
            providers=["CPUExecutionProvider"]
        )
        self.max_length = max_length

    def encode(
        self,
        sentences,
        convert_to_numpy=True,
        convert_to_tensor=False,
        normalize_embeddings=False,
        **kwargs
    ):
        single_input = isinstance(sentences, str)

        if single_input:
            sentences = [sentences]

        if not sentences:
            return np.empty((0, 384), dtype=np.float32)

        inputs = self.tokenizer(
            sentences,
            padding=True,
            truncation=True,
            max_length=self.max_length,
            return_tensors="np"
        )

        model_inputs = {
            name: inputs[name]
            for name in ("input_ids", "attention_mask")
        }

        outputs = self.session.run(None, model_inputs)
        embeddings = outputs[1]

        if normalize_embeddings:
            norms = np.linalg.norm(embeddings, axis=1, keepdims=True)
            embeddings = embeddings / np.maximum(norms, 1e-12)

        embeddings = np.asarray(embeddings, dtype=np.float32)

        if single_input:
            embeddings = embeddings[0]

        if convert_to_tensor:
            import torch
            return torch.from_numpy(embeddings)

        return embeddings
