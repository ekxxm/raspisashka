import streamlit as st

st.set_page_config(
    page_title="Расписашка",
    page_icon="📚",
    layout="wide"
)

# Боковое меню
st.sidebar.title("Расписашка", anchor=False)
st.sidebar.divider()

page = st.sidebar.radio(
    "Навигация",
    [
        "Главная",
        "Группы",
        "Преподаватели",
        "Аудитории",
        "Дисциплины",
        "Расписание",
        "Генерация расписания"
    ]
)

# Главная страница
if page == "Главная":
    st.title("Расписашка", anchor=False)

    st.subheader(
        "Автоматизированная система формирования учебного расписания",
        anchor=False
    )

    st.divider()

    st.header("Добро пожаловать!", anchor=False)

    st.write(
        "Расписашка поможет создавать учебное расписание университета, "
        "распределять занятия и избегать конфликтов."
    )

    st.subheader("Основные разделы", anchor=False)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.info("Группы")
        st.write("Управление учебными группами.")

    with col2:
        st.info("Преподаватели")
        st.write("Список преподавателей университета.")

    with col3:
        st.info("Аудитории")
        st.write("Управление учебными аудиториями.")

    st.divider()

    st.caption("Расписашка | Учебный проект")

else:
    st.title(page, anchor=False)
    st.write("Этот раздел находится в разработке.")