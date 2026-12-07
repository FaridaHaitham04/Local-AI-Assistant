import gradio as gr
import ollama

MODEL_NAME = "qwen2.5-coder:1.5b"  

SYSTEM_PROMPT = (
    "You are an expert coding assistant. "
    "Write clean, correct, well-commented code."
)

def generate_code(prompt):
    response = ollama.chat(
        model=MODEL_NAME,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": prompt},
        ],
    )
    return response["message"]["content"]

demo = gr.Interface(
    fn=generate_code,
    inputs=gr.Textbox(lines=4, label="Describe the function you want"),
    outputs=gr.Markdown(label="Generated code"),
    title="Local AI Coding Assistant",
    description=f"Running locally with Ollama ({MODEL_NAME})",
)

if __name__ == "__main__":
    demo.launch()


    #MODEL_NAME = "qwen2.5-coder:1.5b"  