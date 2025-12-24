from transformers import AutoTokenizer, AutoModelForSeq2SeqLM, Seq2SeqTrainer, Seq2SeqTrainingArguments
from datasets import load_dataset

# Cargar modelo preentrenado
model_name = "facebook/nllb-200-distilled-1.3B"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSeq2SeqLM.from_pretrained(model_name)

# Fine-tuning
training_args = Seq2SeqTrainingArguments(
    output_dir="./my_jivi_translator",
    num_train_epochs=3,
    per_device_train_batch_size=8,
    learning_rate=1e-4,
    evaluation_strategy="epoch",
    save_total_limit=3
)

trainer = Seq2SeqTrainer(
    model=model,
    args=training_args,
    train_dataset=train_data,  # tus datos paralelos
    eval_dataset=eval_data
)

trainer.train()
