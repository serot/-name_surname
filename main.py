import streamlit as st

st.title('Имя - Отчество')

# Словарь соответствий мужских имен и отчеств (для преобразования имя->отчество)
name_to_patronymic = {
    'александр': 'Александрович',
    'алексей': 'Алексеевич',
    'андрей': 'Андреевич',
    'антон': 'Антонович',
    'артем': 'Артемович',
    'владимир': 'Владимирович',
    'дмитрий': 'Дмитриевич',
    'евгений': 'Евгеньевич',
    'иван': 'Иванович',
    'игорь': 'Игоревич',
    'кирилл': 'Кириллович',
    'михаил': 'Михайлович',
    'николай': 'Николаевич',
    'олег': 'Олегович',
    'павел': 'Павлович',
    'петр': 'Петрович',
    'роман': 'Романович',
    'сергей': 'Сергеевич',
    'федор': 'Федорович',
    'юрий': 'Юрьевич',
    'ярослав': 'Ярославович',
    'максим': 'Максимович',
    'владислав': 'Владиславович',
    'станислав': 'Станиславович',
    'виктор': 'Викторович',
    'анатолий': 'Анатольевич',
    'борис': 'Борисович',
    'вадим': 'Вадимович',
    'валентин': 'Валентинович',
    'василий': 'Васильевич',
    'виталий': 'Витальевич',
    'геннадий': 'Геннадьевич',
    'георгий': 'Георгиевич',
    'григорий': 'Григорьевич',
    'даниил': 'Даниилович',
    'егор': 'Егорович',
    'илья': 'Ильич',
    'константин': 'Константинович',
    'лев': 'Львович',
    'леонид': 'Леонидович',
    'никита': 'Никитич',
    'руслан': 'Русланович',
    'семен': 'Семенович',
    'тимофей': 'Тимофеевич',
    'эдуард': 'Эдуардович',
}

# Словарь соответствий женских имен и отчеств (для преобразования имя->отчество для женских имен)
female_name_to_patronymic = {
    'александра': 'Александровна',
    'анна': 'Анновна',
    'екатерина': 'Екатериновна',
    'елена': 'Еленовна',
    'ирина': 'Ириновна',
    'мария': 'Марьевна',
    'наталья': 'Наталиевна',
    'ольга': 'Ольговна',
    'светлана': 'Светлановна',
    'татьяна': 'Татьяновна',
    'юлия': 'Юльевна',
    'анастасия': 'Анастасиевна',
    'валентина': 'Валентиновна',
    'галина': 'Галиновна',
    'дария': 'Дариевна',
    'зоя': 'Зоевна',
    'кира': 'Кировна',
    'лариса': 'Ларисовна',
    'любовь': 'Любовна',
    'маргарита': 'Маргаритовна',
    'надежда': 'Надеждина',
    'оксана': 'Оксановна',
    'полина': 'Полиновна',
    'раиса': 'Раисовна',
    'софия': 'Софиевна',
    'тамара': 'Тамаровна',
}

# Объединяем словари для преобразования имя->отчество
all_name_to_patronymic = {**name_to_patronymic, **female_name_to_patronymic}

# Создаем обратный словарь для преобразования отчество->имя
# Отчество может соответствовать нескольким именам, поэтому используем список
patronymic_to_names = {}
for name, patronymic in all_name_to_patronymic.items():
    patronymic_lower = patronymic.lower()
    if patronymic_lower not in patronymic_to_names:
        patronymic_to_names[patronymic_lower] = []
    patronymic_to_names[patronymic_lower].append(name.capitalize())


# Функция для нормализации ввода (убираем лишние пробелы, приводим к нижнему регистру)
def normalize_input(text):
    if not text:
        return ""
    # Убираем лишние пробелы и приводим к нижнему регистру
    return ' '.join(text.strip().split()).lower()


# Функция для определения пола по окончанию имени (приблизительно)
def guess_gender(name):
    name_lower = name.lower()
    if name_lower.endswith('а') or name_lower.endswith('я'):
        return 'женский'
    else:
        return 'мужской'


# Основная функция приложения
def main():
    st.set_page_config(
        page_title="Имя ↔ Отчество",
        page_icon="👤",
        layout="centered"
    )

    st.title("👤 Преобразователь имени и отчества")
    st.markdown("---")

    # Создаем две колонки для ввода
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Введите имя")
        name_input = st.text_input(
            "Имя:",
            placeholder="Например: Александр",
            key="name_input"
        )

        if st.button("Показать отчество", key="name_to_patr"):
            if name_input:
                normalized_name = normalize_input(name_input)
                # Проверяем в словаре
                if normalized_name in all_name_to_patronymic:
                    patronymic = all_name_to_patronymic[normalized_name]
                    gender = guess_gender(normalized_name)
                    st.success(f"✅ Отчество: **{patronymic}**")
                    st.info(f"👤 Предположительный пол: {gender}")
                else:
                    # Если имени нет в словаре, пробуем найти по окончанию
                    st.warning("⚠️ Имя не найдено в базе данных.")
                    # Показываем возможные варианты
                    suggestions = [name.capitalize() for name in all_name_to_patronymic.keys()
                                   if name.startswith(normalized_name[:2])]
                    if suggestions:
                        st.info(f"💡 Возможно, вы имели в виду: {', '.join(suggestions[:5])}")
            else:
                st.warning("⚠️ Пожалуйста, введите имя.")

    with col2:
        st.subheader("Введите отчество")
        patronymic_input = st.text_input(
            "Отчество:",
            placeholder="Например: Александрович",
            key="patronymic_input"
        )

        if st.button("Показать имя", key="patr_to_name"):
            if patronymic_input:
                normalized_patronymic = normalize_input(patronymic_input)

                # Ищем в обратном словаре
                if normalized_patronymic in patronymic_to_names:
                    names = patronymic_to_names[normalized_patronymic]
                    if len(names) == 1:
                        st.success(f"✅ Имя: **{names[0]}**")
                    else:
                        st.success(f"✅ Возможные имена: **{', '.join(names)}**")
                else:
                    st.warning("⚠️ Отчество не найдено в базе данных.")
                    # Пробуем найти похожие отчества
                    suggestions = [p.capitalize() for p in patronymic_to_names.keys()
                                   if p.startswith(normalized_patronymic[:3])]
                    if suggestions:
                        st.info(f"💡 Возможно, вы имели в виду: {', '.join(suggestions[:5])}")
            else:
                st.warning("⚠️ Пожалуйста, введите отчество.")

    st.markdown("---")

    # Дополнительная информация
    with st.expander("📖 О программе"):
        st.markdown("""
        **Как это работает:**

        1. **Имя → Отчество**: Введите имя, и программа покажет соответствующее отчество.
        2. **Отчество → Имя**: Введите отчество, и программа покажет возможные имена.

        **Особенности:**
        - Поддерживается более 50 имен и отчеств.
        - Программа определяет предполагаемый пол по окончанию имени.
        - Если имя не найдено, программа предложит похожие варианты.

        **Примечание:** База данных содержит наиболее распространенные имена. 
        Если вашего имени нет в списке, вы можете предложить добавить его!
        """)

    # Боковая панель с дополнительной информацией
    st.sidebar.header("📊 Статистика")
    st.sidebar.metric("Всего имен в базе", len(all_name_to_patronymic))
    st.sidebar.metric("Мужских имен", len(name_to_patronymic))
    st.sidebar.metric("Женских имен", len(female_name_to_patronymic))

    st.sidebar.markdown("---")
    st.sidebar.info(
        "💡 **Совет:** Для лучшего результата вводите имя или отчество "
        "с большой буквы или полностью строчными буквами."
    )


if __name__ == "__main__":
    main()