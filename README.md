This project uses LangChain Expression Language (LCEL) to
create a question decomposition workflow.

LCEL pipes are used to connect:
Prompt → LLM → Output Parser

Three chains are implemented:

1. Decomposer:
   Splits a complex question into at most three sub-questions.

2. Answer Chain:
   Generates an Answer + Steps block for each sub-question.

3. Combiner:
   Merges all sub-answers into a concise three-line synthesis.

The modular LCEL design improves readability, reusability,
and maintainability.

The implementation uses RunnableParallel to explicitly demonstrate 
concurrent execution of independent sub-question answering tasks. 
In production, batch() would generally be preferred for a dynamic number 
of homogeneous tasks.

Batch processing can improve performance because multiple
sub-questions can be sent to the model simultaneously instead
of sequentially. This reduces overall latency and increases
throughput when handling many decomposition tasks.


                User Question
                       |
                       v
                +-------------+
                | Decomposer  |
                +-------------+
                       |
         +-------------+-------------+
         |             |             |
         v             v             v
    Answerer 1    Answerer 2    Answerer 3
         |             |             |
         +-------------+-------------+
                       |
                       v
                +-------------+
                |  Combiner   |
                +-------------+
                       |
                       v
                 Final Summary