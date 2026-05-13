from langchain_core.prompts import FewShotPromptTemplate, PromptTemplate

examples = [
    {
        "question": "What affects exchange rates?",
        "answer": "Rates are influenced by interest rates, inflation, political stability, and economic indicators like GDP or employment data.",
    },
    {
        "question": "What is a pip?",
        "answer": "A pip (percentage in point) is the smallest price move in a currency pair. For most pairs, it’s 0.0001. Example: EUR/USD moving from 1.1000 to 1.1001 = 1 pip.",
    },
    {
        "question": "How do I manage risk in forex?",
        "answer": "Use stop-loss orders, limit leverage, diversify trades, and never risk more than 1–2% of your account per trade.",
    },
]

example_prompt = PromptTemplate.from_template("question: {question}\n{answer}")

chat_prompt = FewShotPromptTemplate(
    examples=examples,
    example_prompt=example_prompt,
    suffix="question: {input}",
    input_variables=["input"],
)
