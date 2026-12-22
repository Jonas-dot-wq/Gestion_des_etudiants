import streamlit as st

st.set_page_config(
    page_title="Gestion des étudiants",
    page_icon="🎓"
)

st.title("🎓 Gestion des étudiants")

st.write("Application développée par Jonas Muamba")

st.divider()

nom = st.text_input("Nom de l'étudiant")

python = st.number_input(
    "Note en Python",
    min_value=0,
    max_value=20
)

anglais = st.number_input(
    "Note en anglais",
    min_value=0,
    max_value=20
)

maths = st.number_input(
    "Note en mathématiques",
    min_value=0,
    max_value=20
)

if st.button("Calculer la moyenne"):

    moyenne = (python + anglais + maths) / 3

    st.write("Étudiant :", nom)

    st.write(f"Moyenne : {moyenne:.2f}/20")

    if moyenne >= 10:
        st.success("Étudiant admis !")

    else:
        st.error("Étudiant ajourné.")