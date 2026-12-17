import streamlit as st

from password_generators import (
    MemorablePasswordGenerator,
    PinGenerator,
    RandomPasswordGenerator,
)

st.set_page_config(page_title="Password Generator", page_icon=":lock:")
st.title(":zap: Password Generator")

option = st.radio(
    "Select password type:", ("PIN Code", "Random Password", "Memorable Password")
)

if option == "PIN Code":
    length = st.slider("PIN length:", 4, 32, 6)
    generator = PinGenerator(length)
elif option == "Random Password":
    length = st.slider("Password length:", 8, 64, 16)
    include_numbers = st.toggle("Include numbers")
    include_symbols = st.toggle("Include symbols")
    generator = RandomPasswordGenerator(
        length=length,
        include_numbers=include_numbers,
        include_symbols=include_symbols,
    )
else:
    length = st.slider("Number of words:", 2, 10, 4)
    separator = st.text_input("Separator:", "_")
    capitalize = st.toggle("Capitalize words")
    generator = MemorablePasswordGenerator(
        num_of_words=length,
        separator=separator,
        capitalize=capitalize,
    )

st.button("Generate new")  # any widget change or click reruns the script
st.code(generator.generate(), language=None)
