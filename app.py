import streamlit as st
import sqlite3
from database import create_tables, add_group, get_groups, delete_group

st.set_page_config(
    page_title="Расписашка",
    page_icon="📚",
    layout="wide"
)
create_tables()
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

elif page == "Группы":
    st.title("Учебные группы", anchor=False)

    st.write("Добавление и управление учебными группами университета.")

    st.divider()

    st.subheader("Добавить группу", anchor=False)

    group_name = st.text_input(
        "Название группы",
        placeholder="Например, АСУбз-26-1"
    )

    if st.button("Добавить группу"):
        if group_name.strip():
            try:
                add_group(group_name.strip())
                st.success("Группа успешно добавлена!")
                st.rerun()

            except sqlite3.IntegrityError:
                st.error("Такая группа уже существует.")
        else:
            st.warning("Введите название группы.")

    st.divider()

    st.subheader("Список учебных групп", anchor=False)

    groups = get_groups()

    if groups:
        st.table(
            [
                {"ID": group[0], "Название группы": group[1]}
                for group in groups
            ]
        )

        st.subheader("Удалить группу", anchor=False)

        selected_group = st.selectbox(
            "Выберите группу",
            groups,
            format_func=lambda group: group[1]
        )

        if st.button("Удалить выбранную группу"):
            delete_group(selected_group[0])
            st.success("Группа удалена.")
            st.rerun()

    else:
        st.info("Пока учебных групп нет.")

else:
    st.title(page, anchor=False)
    st.write("Этот раздел находится в разработке.")