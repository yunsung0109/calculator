import streamlit as st
import math

st.title("🧮 고급 계산기 웹앱")

st.write("원하는 연산을 선택하고 값을 입력하세요.")

# 연산 선택
operation = st.selectbox(
    "연산 선택",
    (
        "덧셈 (+)",
        "뺄셈 (-)",
        "곱셈 (×)",
        "나눗셈 (÷)",
        "모듈러 (%)",
        "지수 (x^y)",
        "로그 (log)"
    )
)

# 입력값
num1 = st.number_input("첫 번째 숫자", value=0.0)
num2 = st.number_input("두 번째 숫자", value=0.0)

result = None

# 계산 버튼
if st.button("계산하기"):

    try:
        if operation == "덧셈 (+)":
            result = num1 + num2

        elif operation == "뺄셈 (-)":
            result = num1 - num2

        elif operation == "곱셈 (×)":
            result = num1 * num2

        elif operation == "나눗셈 (÷)":
            if num2 == 0:
                st.error("0으로 나눌 수 없습니다.")
            else:
                result = num1 / num2

        elif operation == "모듈러 (%)":
            result = num1 % num2

        elif operation == "지수 (x^y)":
            result = num1 ** num2

        elif operation == "로그 (log)":
            if num1 <= 0:
                st.error("로그의 진수는 0보다 커야 합니다.")
            elif num2 <= 0 or num2 == 1:
                st.error("로그의 밑은 0보다 크고 1이 아니어야 합니다.")
            else:
                result = math.log(num1, num2)

        if result is not None:
            st.success(f"결과: {result}")

    except Exception as e:
        st.error(f"오류 발생: {e}")
