import streamlit as st
import random

st.title("Meal Generator")
st.session_state.setdefault("preferences", None)
st.session_state.setdefault("meal", None)
st.session_state.setdefault("page", "preferences")

#page styling
st.markdown( """
    <style>
    .stApp{ background-color: #e8f5e9;
    }

    h1, h2, h3 {
        color: #1b5e20;
    }
 .stButton>button {
        background-color: #2e7d32;
        color: white;
        border-radius: 8px;
    }

    .stButton>button:hover {
        background-color: #1b5e20;
        color: white;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# data: meals, recipes, & images
meals = ["Baked Ziti Pasta", "Green Chicken Enchiladas","Chicken Stir Fry", "Vegetable Stir Fry"]
meal_options = {
    "Italian": ["Baked Ziti Pasta"],
    "Mexican":["Green Chicken Enchiladas"],
    "Chinese": ["Chicken Stir Fry"],
    "Vegetarian": ["Vegetable Stir Fry"]
}
meal_images = {
    "Baked Ziti Pasta": "https://sugarspunrun.com/wp-content/uploads/2025/01/Baked-Ziti-Recipe-1-of-1-2.jpg",
    "Green Chicken Enchiladas":"data:image/jpeg;base64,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",
    "Chicken Stir Fry":"https://www.momontimeout.com/wp-content/uploads/2018/11/chicken-stir-fry-733x1103.jpg",
    "Vegetable Stir Fry":"https://ohsweetbasil.com/wp-content/uploads/the-best-easy-stir-fry-vegetables-recipe-6.jpg"
}
recipes = {
    "Baked Ziti Pasta":{
        "description":[],
        "ingredients":["1 (16 ounce) package dry ziti pasta","1 pound bulk hot Italian sausage",
                       "1 (16 ounce) jar spaghetti sauce","1 (8 ounce) package shredded Italian cheese blend"],
        "steps":["1.Preheat an oven to 350 degrees F (175 degrees C).",
"2.Fill a large pot with lightly salted water and bring to a boil. Stir in the ziti, and return to a boil. Cook the pasta uncovered, stirring occasionally, until the pasta has cooked through but is still slightly firm. Drain well.",
"3.While the pasta is cooking, heat a large skillet over medium-high heat and stir in the sausage. Cook and stir until the sausage is crumbly, evenly browned, and no longer pink. Drain and discard any excess grease. Stir in the pasta and spaghetti sauce. Transfer the mixture into a large baking dish, and top with the Italian cheese blend.",
"4.Bake in the preheated oven until the sauce is bubbly and the cheese is melted, about 15 minutes."
] },
    "Green Chicken Enchiladas":{
        "description":[],
        "ingredients":["1 can Medium Green Enchilada Sauce","1 cup onion, chopped","1/4 cup fresh cilantro",
                       "2 cloves garlic, minced", "2 cup chicken breast, cooked and shredded",
                       "1/3 cup Sour cream","1/4 cup oil","8 6-in. corn tortillas", "1/2 cup queso fresco, crumbled",
                       "1/2 tsp chili powder","4 lime wedges"],
        "steps":["1.Preheat oven to 425 degrees.Combine first four ingredients in blender; process until smooth.",
                 "2.In a separate bowl, combine chicken and Sour cream and ½ cup of salsa mixture.",
                 "3.In a medium pan, heat 1 tablespoon of oil. Lightly fry one tortilla at a time for about 10 seconds each. Remove and drain oil on a paper towel. Add more oil to pan as necessary. Spoon about ¼ cup of chicken mixture down center of tortilla; roll up.",
                 "4.Place tortilla, seam side down, in an 11 x7-inch baking dish coated with cooking spray. Repeat procedure with remaining tortillas, oil and chicken mixture.",
                 "5.Pour remaining salsa mixture over enchiladas; sprinkle evenly with Queso Fresco.",
                 "6.Bake at 425 degrees for 18 minutes or until thoroughly heated. Serve with lime wedges. Garnish with cilantro sprigs, if desired."]
    },
    "Chicken Stir Fry":{
        "description":[],
        "ingredients":["1 lb boneless, skinless chicken breast cut into 1 inch cubes",
                       "2 tbsp olive oil divided", "2 cups broccoli florets",
                       "1/2 yellow bell pepper cut into 1 inch pieces",
                       "1/2 red bell pepper cut into 1 inch pieces","1/2 cup baby carrots sliced",
                       "2 tsp minced ginger","2 garlic cloves minced","1 tbsp corn starch",
                       "2 tbsp cold water","1/4 cup low sodium chicken broth",
                       "3 tbsp low sodium soy sauce", "1/4 cup honey","1 tbsp toasted sesame oil",
                       "1/2 tsp crushed red pepper flakes"],
        "steps":["1.For the sauce, in a medium size bowl, whisk together corn starch and water. Add remaining ingredients (chicken broth, soy sauce, honey, and toasted sesame oil, red pepper flakes) and whisk to combine. Set aside.",
                 "2.Add one tablespoon of olive oil to a large skillet or wok and heat over medium high heat.",
                 "3.Add chicken (in batches if necessary) and season with salt and pepper. Cook for 3 to 5 minutes or until cooked through. Remove from skillet.",
                 "4.Reduce heat to medium and add remaining tablespoon of oil to the skillet.",
                 "5.Add broccoli, bell pepper, and carrots and cook, stirring occasionally, just until crisp tender. Add ginger and garlic and cook for an additional minute.",
                 "6.Add chicken back into the skillet and stir to combine.","7.Whisk stir fry sauce and pour over chicken and vegetables and stir gently to combine.",
                 "8.Bring to a boil, stirring occasionally, and let boil for one minute.","9.Serve with rice and/or chow mein if desired."]
    },
"Vegetable Stir Fry":{
        "description":[],
        "ingredients":["2 tbsp olive oil divided", "2 cups broccoli florets", "1 cup sliced zucchini",
                       "1/2 cup sliced mushrooms","1/2 yellow bell pepper cut into 1 inch pieces",
                       "1/2 red bell pepper cut into 1 inch pieces","1/2 cup baby carrots sliced",
                       "2 tsp minced ginger","2 garlic cloves minced","1 tbsp corn starch",
                       "2 tbsp cold water","1/4 cup low sodium chicken broth",
                       "3 tbsp low sodium soy sauce", "1/4 cup honey","1 tbsp toasted sesame oil",
                       "1/2 tsp crushed red pepper flakes"],
        "steps":["1.For the sauce, in a medium size bowl, whisk together corn starch and water. Add remaining ingredients (chicken broth, soy sauce, honey, and toasted sesame oil, red pepper flakes) and whisk to combine. Set aside.",
                 "2.Add one tablespoon of olive oil to a large skillet or wok and heat over medium high heat.",
                 "3.Reduce heat to medium and add remaining tablespoon of oil to the skillet.",
                 "4.Add broccoli, bell pepper, and carrots and cook, stirring occasionally, just until crisp tender. Add ginger and garlic and cook for an additional minute.",
                 "6.Whisk stir fry sauce and pour over vegetables and stir gently to combine.",
                 "7.Bring to a boil, stirring occasionally, and let boil for one minute.","8.Serve with rice and/or chow mein if desired."]
    }
}

#logic
def get_filtered_meals():
    preference = st.session_state.preferences
    cuisine = preference["cuisine"]
    diet = preference["diet"]

    filtered = meal_options.get(cuisine, meals)

    if diet == "Vegetarian":
        filtered = [m for m in filtered if "Chicken" not in m]
        if "Vegetable Stir Fry" not in filtered:
            filtered.append("Vegetable Stir Fry")

    return filtered if filtered else meals

def generate_meal():
    filtered = get_filtered_meals()
    st.session_state.meal = random.choice(filtered)

#Preferences Page
if st.session_state.page == "preferences":
    st.header("Set Preferences")
    cuisine = st.selectbox("Cuisine:", ["None","Chinese", "Italian", "Mexican"])
    diet = st.selectbox ("Dietary Needs", ["None", "Vegetarian", "Vegan", ])
    allergies = st.selectbox("Allergies:", ["None", "Dairy", "Nuts", "Soy"])
    spice = st.selectbox("Spice Level:", ["Mild", "Medium", "Hot", "Extra Hot"])
    cooking = st.selectbox("Cooking Time:", [" <= 15min", "<= 45min","< 1 hour"])

    if st.button ("Submit"):
        st.session_state.preferences = {
        "cuisine": cuisine,
        "diet": diet,
        "allergies": allergies,
        "spice": spice,
        "cooking": cooking,

    }
        st.session_state.page= "meal"
        st.session_state.meal = None
        st.rerun()

#Meal Page
elif st.session_state.page == "meal":
    st.header("Meal Suggestion")

    if st.session_state.preferences is None:
        st.error("Please set preferences")
    else:
       if st.session_state.meal is None:
           generate_meal()
       st.subheader(st.session_state.meal)
       col1, col2, col3 = st.columns(3)
       with col1:
           if st.button("Back"):
               st.session_state.page = "preferences"
               st.session_state.meal = None
               st.rerun()

       with col2:
           if st.button("Recipe"):
               st.session_state.page = "recipe"
               st.rerun()

       with col3:
           if st.button("New Meal"):
               generate_meal()
               st.rerun()

#Recipe page
elif st.session_state.page == "recipe":
    st.header("Recipe")
    meal = st.session_state.meal

    if meal and meal in meal_images:
        st.image(meal_images[meal],use_container_width= True)

    if meal and meal in recipes:
        st.subheader(meal)
        st.write("Description:")
        st.write(recipes[meal]["description"])
        st.write("Ingredients:")
        st.write(recipes[meal]["ingredients"])
        st.write("Steps:")
        st.write(recipes[meal]["steps"])
    else:
        st.error("No recipe found")
    if st.button("Back"):
        st.session_state.page = "meal"
        st.rerun()
