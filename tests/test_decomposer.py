from pipeline import decomposer
from pipeline import extract_subquestions


def test_max_three_subquestions():

    question = """
    Explain how electric vehicles impact
    the environment, economy,
    and transportation infrastructure.
    """

    result = decomposer.invoke(
        {"question": question}
    )

    sub_questions = extract_subquestions(
        result
    )

    assert len(sub_questions) <= 3