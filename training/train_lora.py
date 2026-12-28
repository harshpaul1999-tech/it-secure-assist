"""Optional QLoRA SFT for the educational corpus; use a GPU runtime."""
import argparse
import json
from pathlib import Path

from datasets import Dataset
from peft import LoraConfig
from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig
from trl import SFTConfig, SFTTrainer


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--model", default="Qwen/Qwen2.5-0.5B-Instruct")
    p.add_argument("--epochs", type=int, default=3)
    p.add_argument("--output", default="outputs/it-secure-assist-lora")
    args = p.parse_args()
    if not 1 <= args.epochs <= 25:
        raise SystemExit("epochs must be between 1 and 25")

    root = Path(__file__).resolve().parents[1]
    rows = [json.loads(line) for line in (root / "data" / "knowledge.jsonl").read_text().splitlines() if line]
    conversations = [{"messages": [
        {"role": "system", "content": "You are an educational IT security assistant. Be concise, state uncertainty, and do not invent policy or incident-response instructions."},
        {"role": "user", "content": r["training_user"]},
        {"role": "assistant", "content": r["training_assistant"] + f"\nSource: {r['source_title']} ({r['source_url']})"},
    ]} for r in rows]
    dataset = Dataset.from_list(conversations)
    tokenizer = AutoTokenizer.from_pretrained(args.model)
    quant = BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_quant_type="nf4", bnb_4bit_compute_dtype="bfloat16")
    model = AutoModelForCausalLM.from_pretrained(args.model, quantization_config=quant, device_map="auto")
    trainer = SFTTrainer(
        model=model,
        processing_class=tokenizer,
        train_dataset=dataset,
        peft_config=LoraConfig(r=16, lora_alpha=32, lora_dropout=0.05, bias="none", task_type="CAUSAL_LM", target_modules="all-linear"),
        args=SFTConfig(
            output_dir=args.output,
            num_train_epochs=args.epochs,
            per_device_train_batch_size=2,
            gradient_accumulation_steps=8,
            learning_rate=2e-4,
            logging_steps=2,
            save_strategy="epoch",
            max_seq_length=768,
            report_to="none",
            bf16=True,
            gradient_checkpointing=True,
        ),
    )
    trainer.train()
    trainer.save_model(args.output)
    tokenizer.save_pretrained(args.output)
    print(f"Saved LoRA adapter to {args.output}")


if __name__ == "__main__":
    main()
