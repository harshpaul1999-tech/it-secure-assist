# Google Colab T4 training guide

This project uses a small instruction dataset to demonstrate the workflow, not to claim production model quality.

1. Create a Colab notebook, select **Runtime → Change runtime type → T4 GPU**, and clone this repository.
2. Install the optional stack in a cell:

   ```bash
   pip install -U transformers datasets peft trl bitsandbytes accelerate scikit-learn
   ```

3. Confirm the GPU is visible with `!nvidia-smi`.
4. Run the training script from the repository root:

   ```bash
   python training/train_lora.py --epochs 3 --output outputs/it-secure-assist-lora
   ```

5. Download or copy the adapter folder before the Colab runtime expires. Do not commit large model weights to GitHub.
6. Record the base model ID/revision, package versions, GPU, run date, epoch count, and training logs in your project report. The script rejects epoch values above 25.
7. Evaluate the retrieval baseline with `python evaluate.py`. For a fair fine-tuned-model comparison, add an inference harness and score the same held-out questions with a human rubric for correctness, relevance, citation support, and safe abstention. Do not tune against the held-out answers.

## Notes

- The training file uses 4-bit NF4 quantization and LoRA adapters to fit a small model on a constrained GPU.
- Colab package APIs can change. If the installed TRL release changes `SFTConfig` argument names, pin a compatible TRL release and document it in the run record.
- This dataset is small and intentionally source-linked. Fine-tuning can teach response style and topic vocabulary; it cannot guarantee factual accuracy or currentness. Keep source-grounded retrieval in the user-facing bot.
- Do not train on confidential tickets, credentials, personal data, or incident information without explicit rights and a privacy review.
