import requests
import streamlit as st

#streamlit run app/app.py

st.title("Кредитная карта бомжихи")
st.write("Новая кредитная карта с мгновенным одобрением")

with st.form("Подать заявку"):
    age = st.number_input("Ваш возраст", min_value=18)
    income = st.number_input("Ваш доход в тысячах рублей", min_value=0)
    education = st.checkbox("У меня есть высшее образование")
    work = st.checkbox("У меня есть работа")
    car = st.checkbox("У меня есть машина")
    submit = st.form_submit_button("Подать заявку")
if submit:
    data = {"age": age, "income": income, "education": education, "work": work, "car": car}
    response = requests.post("http://0.0.0.0:8000/score", json=data)
    if response.json()["approved"]:
        st.success("Поздравляем, ваша заявка оформлена")
    else:
        st.success("Подобрали для вас альтернативу - продукция фирмы \"моя цена\"")