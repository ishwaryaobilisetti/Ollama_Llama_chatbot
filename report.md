# Project Report: Offline E-commerce Chatbot Evaluation

## 1. Project Overview
This project successfully deployed a functional, offline customer support chatbot for "Chic Boutique" using **Ollama** and Meta's **Llama 3.2 (3B)** model. The implementation ensures 100% data privacy and zero API costs by running all inference locally.

## 2. Methodology
- **Model**: Llama 3.2 3B (Instruct-tuned)
- **Data**: 20 queries adapted from the Ubuntu Dialogue Corpus to an e-commerce context.
- **Prompting Techniques**:
    - **Zero-Shot**: Direct instruction without examples.
    - **One-Shot**: Instruction plus one illustrative example of a return policy response.
- **Evaluation**: Manual scoring (1-5) across Relevance, Coherence, and Helpfulness.

## 3. Quantitative Analysis

| Metric | Zero-Shot Average | One-Shot Average |
|--------|-------------------|------------------|
| Relevance | 4.85 | 4.75 |
| Coherence | 5.00 | 5.00 |
| Helpfulness | 4.85 | 4.75 |

*Note: Scores are based on a 20-query sample (40 total responses).*

## 4. Qualitative Observations
### 4.1 Impact of One-Shot Prompting
The One-Shot prompting technique had a noticeable impact on the model's **output formatting**. Because the single example provided in the template used quotes (`"Agent Response: ..."`), the model consistently wrapped its "One-Shot" responses in double quotes and adopted a slightly more formal, "customer service" tone.

### 4.2 Model Limitations
- **Real-Time Data**: Both methods correctly identified that they lacked real-time inventory and shipping data (e.g., Query 19 regarding specific dress sizes).
- **Nuance**: In Query 10 (Summer Sale returns), the One-Shot method was more decisive in providing a policy, whereas Zero-Shot was slightly more evasive.

## 5. Conclusion
Llama 3.2 3B is highly suitable for offline customer support tasks. It demonstrates excellent instruction-following capabilities and can be easily steered using few-shot prompting to match specific brand tones or formatting requirements. For an e-commerce deployment, the model would benefit from being integrated with a RAG (Retrieval-Augmented Generation) system to provide accurate, real-time policy and inventory data.
