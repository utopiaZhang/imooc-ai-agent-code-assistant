import queue
from langchain_core.output_parsers import StrOutputParser, CommaSeparatedListOutputParser, JsonOutputParser
from langchain.output_parsers import BooleanOutputParser, DatetimeOutputParser
from langchain_core.prompts import ChatPromptTemplate
from mcp.types import Role

from app.bailian.common import chat_prompt_template, llm

# parser = StrOutputParser()
# parser = CommaSeparatedListOutputParser()
# parser = BooleanOutputParser()
# parser = JsonOutputParser()


parser = StrOutputParser()
chain = chat_prompt_template | llm 
respStream = chain.stream(input={"role": "计算", "domain": "数据计算", "question": "100*100"})
for chunk in respStream:
    print(chunk.content, end="")

print("\n")

parser = CommaSeparatedListOutputParser()
chain = chat_prompt_template | llm | parser
resp = chain.invoke(input={"role": "计算", "domain": "数据计算", "question": "100*100"})
print(f"resp1: {resp}")


parser = DatetimeOutputParser()
instructions = parser.get_format_instructions()
print(f"instructions: {instructions}")
chat_prompt_template = ChatPromptTemplate.from_messages([
    ("system", f"必须按照以下格式返回日期时间：{instructions}"),
    ("human", "请将以下自然语言转换为标准日期时间格式：{text}")
])

chain = chat_prompt_template | llm | parser

resp = chain.invoke({"text": "二零二五年五月一日上午十点十分"})

print(f"resp2: {resp}")

prompt = chat_prompt_template.format(
    text="二零二五年五月一日上午十点十分"
)

prompt = chat_prompt_template.format_messages(
    text="二零二五年五月一日上午十点十分"
)
resp = chain.invoke(prompt)
print(f"resp3: {resp}")
