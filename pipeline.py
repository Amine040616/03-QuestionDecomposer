import os
from dotenv import load_dotenv
from langchain_core.runnables import RunnableParallel
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from concurrent.futures import ThreadPoolExecutor
import time

from langchain_groq import ChatGroq

load_dotenv()

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY")
)

parser = StrOutputParser()


# -----------------------------
# DECOMPOSER
# -----------------------------
decompose_prompt = ChatPromptTemplate.from_template(
"""
You are a question decomposition expert.

Break the following question into at most 3 sub-questions.

Question:
{question}

Return only a numbered list.
"""
)

decomposer = (
    decompose_prompt
    | llm
    | parser
)


# -----------------------------
# SUB ANSWERER
# -----------------------------
answer_prompt = ChatPromptTemplate.from_template(
"""
Answer the following question.

Question:
{question}

Provide:
Answer:
Steps:
"""
)

answer_chain = (
    answer_prompt
    | llm
    | parser
)


# -----------------------------
# COMBINER
# -----------------------------
combine_prompt = ChatPromptTemplate.from_template(
"""
Using the following answers:

{answers}

Create a final synthesis in exactly 3 lines.
"""
)

combiner = (
    combine_prompt
    | llm
    | parser
)


def extract_subquestions(text):
    lines = text.split("\n")

    questions = []

    for line in lines:
        line = line.strip()

        if (
            line.startswith("1")
            or line.startswith("2")
            or line.startswith("3")
        ):
            questions.append(line)

    return questions[:3]

def answer_single_question(question):
    return answer_chain.invoke(
        {"question": question}
    )

def run_pipeline(question):

    decomposition = decomposer.invoke(
        {"question": question}
    )

    sub_questions = []

    if decomposition:
        sub_questions = extract_subquestions(
            decomposition
        )

    start = time.time()

    answers = answer_subquestions_parallel(
        sub_questions
    )

    elapsed = round(
        time.time() - start,
        2
    )

    synthesis = combiner.invoke(
        {
            "answers": "\n\n".join(answers)
        }
    )

    return {
        "decomposition": decomposition,
        "answers": answers,
        "synthesis": synthesis,
        "elapsed": elapsed
    }

def answer_subquestions_parallel(sub_questions):

    with ThreadPoolExecutor(
        max_workers=3
    ) as executor:

        results = list(
            executor.map(
                answer_single_question,
                sub_questions
            )
        )

    return results