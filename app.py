import streamlit as st
from dotenv import load_dotenv
from google import genai

st.set_page_config(
    page_title="AI Recipe Generator",
    page_icon="🍳",
    layout="centered"
)

load_dotenv()
client = genai.Client()


def generate_recipe(ingredients, cuisine, diet):
    prompt = f"""
    Generate one food recipe using these ingredients: {ingredients}
    Cuisine: {cuisine}
    Diet: {diet}

    Keep the recipe under 100 words.
    Include a recipe name and short cooking steps.
    """
    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=prompt
    )
    return response.text


st.title("🍳 AI Recipe Generator")
st.caption("Turn the ingredients you have into a quick recipe.")

ingredients = st.text_area(
    "What ingredients do you have?",
    placeholder="e.g. tomatoes, lentils, onion, cumin",
    height=100
)

col1, col2 = st.columns(2)

with col1:
    diet = st.selectbox(
        "Diet",
        ["Any", "Vegan", "Jain", "Vegetarian"]
    )

with col2:
    cuisine = st.selectbox(
        "Cuisine",
        ["Any", "American", "Italian", "Thai",
         "Mexican", "Indian", "Chinese"]
    )

if "recipe" not in st.session_state:
    st.session_state.recipe = None

if st.button("Generate Recipe", type="primary", use_container_width=True):
    if not ingredients.strip():
        st.warning("Please enter some ingredients.")
    else:
        try:
            with st.spinner("Cooking up your recipe..."):
                st.session_state.recipe = generate_recipe(
                    ingredients, cuisine, diet
                )
        except Exception as e:
            st.error("Could not generate the recipe. Check your API key, model and connection.")

if st.session_state.recipe:
    st.divider()
    st.subheader("Your Recipe")
    with st.container(border=True):
        st.markdown(st.session_state.recipe)