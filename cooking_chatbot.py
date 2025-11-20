import tkinter as tk
from tkinter import messagebox

recipes = {
    "veg fried rice": {
        "ingredients": [
            "1 cup cooked rice",
            "1/4 cup green peas",
            "1/4 cup chopped carrot",
            "1/4 cup chopped onion",
            "1 tbsp soy sauce",
            "1 tbsp oil",
            "Salt to taste"
        ],
        "important": "rice",
        "calories": 400,
        "protein": "8g",
        "fat": "10g",
        "keywords": ["fried rice", "veg rice", "vegetable rice"],
        "difficulty": "Medium",
        "time": "30 minutes",
        "steps": [
            "Cook rice and let it cool completely to avoid stickiness.",
            "Heat oil in a pan and sauté onions until translucent.",
            "Add carrots and green peas, stir-fry for 4–5 minutes.",
            "Add the cooked rice to the pan and mix well.",
            "Pour soy sauce and salt, mix thoroughly on high flame for 2 minutes.",
            "Serve hot, optionally garnished with spring onions."
        ]
    },

    "egg fried rice": {
        "ingredients": [
            "1 cup cooked rice",
            "2 eggs",
            "1/4 cup chopped onion",
            "1/4 cup green peas",
            "1 tbsp soy sauce",
            "1 tbsp oil",
            "Salt and pepper to taste"
        ],
        "important": ["rice", "egg"],
        "calories": 420,
        "protein": "12g",
        "fat": "12g",
        "keywords": ["egg fried rice", "rice", "quick meal"],
        "difficulty": "Medium",
        "time": "25 minutes",
        "steps": [
            "Scramble eggs in a pan and set aside.",
            "Heat oil and sauté onions until soft.",
            "Add peas and cook for a few minutes.",
            "Add cooked rice, soy sauce, salt, and pepper. Mix well.",
            "Add scrambled eggs and stir everything together.",
            "Serve hot."
        ]
    },

    "chicken fried rice": {
        "ingredients": [
            "1 cup cooked rice",
            "1/2 cup cooked chicken (shredded)",
            "1/4 cup chopped carrot",
            "1/4 cup chopped onion",
            "1 tbsp soy sauce",
            "1 tbsp oil",
            "Salt and pepper to taste"
        ],
        "important": ["rice", "chicken"],
        "calories": 480,
        "protein": "20g",
        "fat": "14g",
        "keywords": ["chicken fried rice", "rice", "non-veg"],
        "difficulty": "Medium",
        "time": "30 minutes",
        "steps": [
            "Heat oil in a pan. Add onions and sauté.",
            "Add carrots and stir-fry.",
            "Add shredded chicken, soy sauce, and mix.",
            "Add cooked rice, salt, and pepper. Stir well.",
            "Serve hot."
        ]
    },

    "veg biriyani": {
        "ingredients": [
            "1 cup basmati rice",
            "1/2 cup mixed vegetables",
            "1/2 onion, sliced",
            "1/4 cup curd",
            "1 tsp biryani masala",
            "1 tbsp oil or ghee",
            "Salt to taste",
            "Whole spices (bay leaf, clove, cardamom)"
        ],
        "important": "rice",
        "calories": 450,
        "protein": "9g",
        "fat": "11g",
        "keywords": ["biryani", "veg", "spiced rice"],
        "difficulty": "Medium",
        "time": "40 minutes",
        "steps": [
            "Cook rice separately and set aside.",
            "Sauté whole spices and onions in ghee.",
            "Add vegetables and cook with curd and biryani masala.",
            "Layer rice over cooked veggies and steam for 10 minutes.",
            "Serve hot with raita."
        ]
    },

    "chicken biriyani": {
        "ingredients": [
            "1 cup basmati rice",
            "1/2 cup marinated chicken",
            "1 onion, sliced",
            "1/4 cup curd",
            "1 tsp biryani masala",
            "1 tbsp oil or ghee",
            "Salt to taste",
            "Whole spices (bay leaf, clove, cinnamon)"
        ],
        "important": ["rice", "chicken"],
        "calories": 520,
        "protein": "20g",
        "fat": "18g",
        "keywords": ["biryani", "chicken", "non-veg"],
        "difficulty": "Hard",
        "time": "50 minutes",
        "steps": [
            "Cook chicken with spices, curd, and onions.",
            "Parboil rice and layer over chicken.",
            "Add ghee, cover, and cook on low flame.",
            "Serve hot with boiled egg or raita."
        ]
    },

    "paneer biriyani": {
        "ingredients": [
            "1 cup basmati rice",
            "1/2 cup paneer cubes",
            "1/2 onion, sliced",
            "1/4 cup curd",
            "1 tsp biryani masala",
            "1 tbsp oil or ghee",
            "Salt to taste",
            "Whole spices"
        ],
        "important": ["rice", "paneer"],
        "calories": 460,
        "protein": "16g",
        "fat": "14g",
        "keywords": ["biryani", "paneer", "vegetarian"],
        "difficulty": "Medium",
        "time": "40 minutes",
        "steps": [
            "Fry paneer lightly and set aside.",
            "Sauté spices and onion in ghee, add curd and masala.",
            "Mix in fried paneer and layer rice over it.",
            "Cook covered on low flame for 10 minutes.",
            "Serve with raita."
        ]
    },

    "mushroom biriyani": {
        "ingredients": [
            "1 cup basmati rice",
            "1/2 cup mushrooms, sliced",
            "1/2 onion, sliced",
            "1/4 cup curd",
            "1 tsp biryani masala",
            "1 tbsp oil or ghee",
            "Salt to taste",
            "Whole spices"
        ],
        "important": ["rice", "mushroom"],
        "calories": 440,
        "protein": "10g",
        "fat": "12g",
        "keywords": ["biryani", "mushroom", "veg"],
        "difficulty": "Medium",
        "time": "40 minutes",
        "steps": [
            "Sauté onions, spices, and mushrooms.",
            "Add curd and biryani masala.",
            "Layer cooked rice on top.",
            "Cook covered for 10–15 minutes.",
            "Serve with salad or curd."
        ]
    },

    "lemon rice": {
        "ingredients": [
            "1 cup cooked rice",
            "1/4 tsp Cumin seeds ",
            "1/4 Mustard seeds",
            "Dry red chilies",
            "Curry leaves",
            "1 green chili",
            "1 tbsp oil",
            "Juice of 1 lemon",
            "Salt to taste",
            "Curry leaves"
        ],
        "important": "lemon",
        "calories": 300,
        "protein": "5g",
        "fat": "9g",
        "keywords": ["lemon rice", "quick meal"],
        "difficulty": "Easy",
        "time": "15 minutes",
        "steps": [
            "Heat oil, splutter mustard seeds.",
            "Add chili, curry leaves, and rice.",
            "Add lemon juice and salt. Mix well.",
            "Serve warm."
        ]
    },

   "tomato rice": {
        "ingredients": [
            "1 cup cooked rice",
            "1 large tomato, chopped",
            "1/2 onion, chopped",
            "1 green chili",
            "1/4 tsp mustard seeds",
            "1/4 tsp turmeric",
            "1/2 tsp chili powder",
            "1 tbsp oil",
            "Salt to taste"
        ],
        "important": "tomato",
        "calories": 320,
        "protein": "5g",
        "fat": "10g",
        "keywords": ["tomato rice", "south indian", "spicy rice"],
        "difficulty": "Easy",
        "time": "20 minutes",
        "steps": [
            "Heat oil, add mustard seeds and let them splutter.",
            "Add onions, green chili and sauté till soft.",
            "Add chopped tomato, turmeric, chili powder and salt. Cook till mushy.",
            "Add cooked rice and mix thoroughly.",
            "Serve hot with raita or plain curd."
        ]
    },

    "jeera rice": {
        "ingredients": [
            "1 cup cooked basmati rice",
            "1 tsp cumin seeds",
            "1 tbsp ghee or oil",
            "Salt to taste"
        ],
        "important": "cumin",
        "calories": 280,
        "protein": "4g",
        "fat": "8g",
        "keywords": ["jeera rice", "simple rice", "indian"],
        "difficulty": "Easy",
        "time": "15 minutes",
        "steps": [
            "Heat ghee in a pan and add cumin seeds.",
            "Let them splutter and add cooked rice.",
            "Add salt and stir gently until heated through.",
            "Serve with dal or curry."
        ]
    },

    "egg curry": {
        "ingredients": [
            "2 boiled eggs",
            "1 onion, chopped",
            "1 tomato, chopped",
            "1/2 tsp ginger garlic paste",
            "1/2 tsp turmeric",
            "1/2 tsp chili powder",
            "1/2 tsp garam masala",
            "1 tbsp oil",
            "Salt to taste"
        ],
        "important": "egg",
        "calories": 300,
        "protein": "13g",
        "fat": "18g",
        "keywords": ["egg curry", "indian", "spicy curry"],
        "difficulty": "Medium",
        "time": "30 minutes",
        "steps": [
            "Heat oil and sauté onions till golden.",
            "Add ginger garlic paste, tomatoes and cook till soft.",
            "Add spices and cook the masala well.",
            "Add water to adjust gravy and drop in boiled eggs.",
            "Simmer for 5–10 minutes and serve with rice or roti."
        ]
    },

    "chicken curry": {
        "ingredients": [
            "1/2 kg chicken pieces",
            "1 onion, chopped",
            "1 tomato, chopped",
            "1/2 cup curd",
            "1 tsp ginger garlic paste",
            "1/2 tsp turmeric",
            "1 tsp chili powder",
            "1 tsp garam masala",
            "1 tbsp oil",
            "Salt to taste"
        ],
        "important": "chicken",
        "calories": 550,
        "protein": "25g",
        "fat": "24g",
        "keywords": ["chicken curry", "non-veg", "spicy"],
        "difficulty": "Medium",
        "time": "45 minutes",
        "steps": [
            "Heat oil, sauté onions till golden.",
            "Add ginger garlic paste, tomatoes, and spices.",
            "Add chicken and cook until no longer pink.",
            "Add curd, cover, and simmer until chicken is cooked.",
            "Serve hot with rice or chapati."
        ]
    },

    "paneer curry": {
        "ingredients": [
            "1/2 cup paneer cubes",
            "1 onion, chopped",
            "1 tomato, chopped",
            "1/2 tsp ginger garlic paste",
            "1/2 tsp turmeric",
            "1/2 tsp garam masala",
            "1 tbsp cream (optional)",
            "1 tbsp oil",
            "Salt to taste"
        ],
        "important": "paneer",
        "calories": 360,
        "protein": "12g",
        "fat": "20g",
        "keywords": ["paneer curry", "vegetarian", "north indian"],
        "difficulty": "Medium",
        "time": "30 minutes",
        "steps": [
            "Sauté onions, ginger, garlic paste, and tomatoes.",
            "Add spices and cook well.",
            "Add paneer cubes and a bit of water or cream.",
            "Simmer for 5–7 minutes.",
            "Serve with naan or rice."
        ]
    },
    "prawns curry": {
        "ingredients": [
            "1/2 kg prawns, cleaned",
            "1 onion, chopped",
            "1 tomato, chopped",
            "1/2 tsp turmeric",
            "1 tsp red chili powder",
            "1/2 tsp garam masala",
            "1 tsp ginger garlic paste",
            "1 tbsp oil",
            "Salt to taste"
        ],
        "important": "prawns",
        "calories": 400,
        "protein": "22g",
        "fat": "16g",
        "keywords": ["prawns curry", "seafood", "non-veg"],
        "difficulty": "Medium",
        "time": "35 minutes",
        "steps": [
            "Heat oil and sauté onion till golden.",
            "Add ginger garlic paste, tomato, and spices.",
            "Add prawns and cook until they turn pink and curl.",
            "Add a little water and simmer for 5 minutes.",
            "Serve with steamed rice."
        ]
    },

    "potato curry": {
        "ingredients": [
            "2 potatoes, boiled and cubed",
            "1 onion, chopped",
            "1 tomato, chopped",
            "1/2 tsp turmeric",
            "1/2 tsp red chili powder",
            "1/2 tsp mustard seeds",
            "1 tbsp oil",
            "Salt to taste"
        ],
        "important": "potato",
        "calories": 280,
        "protein": "4g",
        "fat": "9g",
        "keywords": ["potato curry", "vegetarian", "simple curry"],
        "difficulty": "Easy",
        "time": "25 minutes",
        "steps": [
            "Heat oil, add mustard seeds and let them splutter.",
            "Sauté onion and tomato until soft.",
            "Add spices and mix well.",
            "Add cubed potatoes and stir gently.",
            "Simmer for 5 minutes and serve."
        ]
    },

    "sambar": {
        "ingredients": [
            "1/2 cup toor dal",
            "1 cup mixed vegetables",
            "1 tbsp sambar powder",
            "1/2 tsp turmeric",
            "1 tsp tamarind pulp",
            "1/2 tsp mustard seeds",
	    "1/4 tsp cumin",
            "Few curry leaves",
            "1 tbsp oil",
            "Salt to taste"
        ],
        "important": "sambar powder",
        "calories": 220,
        "protein": "9g",
        "fat": "6g",
        "keywords": ["sambar", "south indian", "dal"],
        "difficulty": "Medium",
        "time": "35 minutes",
        "steps": [
            "Cook dal until soft and mash it.",
            "Boil vegetables separately.",
            "Mix dal, vegetables, turmeric, sambar powder, and tamarind.",
            "Simmer for 10 minutes.",
            "Add mustard seeds and curry leaves tempered in oil.",
            "Serve with rice or idli."
        ]
    },

    "rasam": {
        "ingredients": [
            "2 tomatoes, chopped",
            "1/4 tsp turmeric",
            "1/2 tsp rasam powder",
            "1/2 tsp mustard seeds",
            "1/4 tsp cumin",
            "Few curry leaves",
	    "dry red chilli",
            "1 tbsp tamarind pulp",
            "1 tbsp oil",
            "Salt to taste"
        ],
        "important": "rasam powder",
        "calories": 100,
        "protein": "2g",
        "fat": "4g",
        "keywords": ["rasam", "south indian", "spicy soup"],
        "difficulty": "Easy",
        "time": "20 minutes",
        "steps": [
            "Boil tomatoes with tamarind and rasam powder.",
            "Simmer for 10 minutes.",
            "Prepare tempering with mustard seeds, cumin, curry leaves, and dry red chilli in oil.",
            "Add to rasam and serve hot."
        ]
    },

    "dal and tomato": {
        "ingredients": [
            "1/2 cup toor dal",
            "1 tomato, chopped",
            "1/2 tsp turmeric",
            "1/2 tsp mustard seeds",
	    "1/4 tsp cumin",
            "1 green chili",
	    "dry red chilli",
	    "Few curry leaves",
            "1 tbsp oil",
            "Salt to taste"
        ],
        "important": "dal",
        "calories": 230,
        "protein": "8g",
        "fat": "5g",
        "keywords": ["dal", "tomato dal", "lentils"],
        "difficulty": "Easy",
        "time": "30 minutes",
        "steps": [
            "Pressure cook dal with turmeric and tomato.",
            "Mash the dal and simmer with salt.",
            "Prepare tempering with mustard seeds, cumin, curry leaves, chili, and dry red chilli in oil.",
            "Add to dal and serve with rice."
        ]
    },

    "dal and mango": {
        "ingredients": [
            "1/2 cup toor dal",
            "1 small raw mango, peeled and chopped",
            "1/2 tsp turmeric",
            "1 green chili",
	    "dry red chilli",
            "1/2 tsp mustard seeds",
            "Few curry leaves",
            "1 tbsp oil",
            "Salt to taste"
        ],
        "important": "raw mango",
        "calories": 240,
        "protein": "8g",
        "fat": "6g",
        "keywords": ["dal", "mango dal", "lentils"],
        "difficulty": "Medium",
        "time": "35 minutes",
        "steps": [
            "Pressure cook dal with turmeric and mango until soft.",
            "Mash the dal and simmer with salt and chili.",
            "Prepare tempering with mustard seeds, curry leaves, and dry red chilli in oil.",
            "Add to dal and serve with rice."
        ]
    },

    "butter chicken": {
        "ingredients": [
            "1/2 kg chicken",
            "1/2 cup tomato puree",
            "1/4 cup cream",
            "1 tsp ginger garlic paste",
            "1/2 tsp turmeric",
            "1 tsp garam masala",
            "1 tsp chili powder",
            "2 tbsp butter",
            "Salt to taste"
        ],
        "important": "chicken",
        "calories": 600,
        "protein": "28g",
        "fat": "28g",
        "keywords": ["butter chicken", "murg makhani", "north indian"],
        "difficulty": "Medium",
        "time": "45 minutes",
        "steps": [
            "Marinate chicken with spices and yogurt, then cook until done.",
            "In butter, cook tomato puree with spices.",
            "Add chicken and simmer with cream.",
            "Serve hot with naan or rice."
        ]
    },

    "kadai paneer": {
        "ingredients": [
            "1 cup paneer cubes",
            "1/2 cup capsicum, sliced",
            "1 onion, sliced",
            "1 tomato, pureed",
            "1/2 tsp chili powder",
            "1/2 tsp garam masala",
            "1 tsp coriander powder",
            "1 tbsp oil",
            "Salt to taste"
        ],
        "important": "paneer",
        "calories": 400,
        "protein": "14g",
        "fat": "18g",
        "keywords": ["kadai paneer", "north indian", "vegetarian"],
        "difficulty": "Medium",
        "time": "30 minutes",
        "steps": [
            "Heat oil and sauté onions, capsicum.",
            "Add tomato puree and spices.",
            "Add paneer cubes and toss well.",
            "Cook for 5 minutes and serve with roti."
        ]
    },

    "dosa with chutney": {
        "ingredients": [
            "1 cup dosa batter",
            "1/2 tsp oil",
            "Chutney for serving"
        ],
        "important": "dosa batter",
        "calories": 250,
        "protein": "6g",
        "fat": "4g",
        "keywords": ["dosa", "chutney", "south indian"],
        "difficulty": "Easy",
        "time": "20 minutes",
        "steps": [
            "Heat a pan and pour a ladle of batter.",
            "Spread thin and drizzle oil around.",
            "Cook until crisp and serve with chutney."
        ]
    },

    "idli with sambar and chutney": {
        "ingredients": [
            "1 cup idli batter",
            "Sambar",
            "Chutney"
        ],
        "important": "idli batter",
        "calories": 300,
        "protein": "8g",
        "fat": "4g",
        "keywords": ["idli", "sambar", "chutney", "breakfast"],
        "difficulty": "Medium",
        "time": "25 minutes",
        "steps": [
            "Pour batter into idli molds and steam for 10–12 minutes.",
            "Serve hot with sambar and chutney."
        ]
    },

    "masala dosa": {
        "ingredients": [
            "1 cup dosa batter",
            "1/2 tsp oil",
            "1 potato, boiled and mashed",
            "1/4 onion, chopped",
            "1/4 tsp mustard seeds",
            "1 green chili, chopped",
            "A few curry leaves",
            "1/4 tsp turmeric",
            "Salt to taste"
        ],
        "important": "dosa batter",
        "calories": 350,
        "protein": "7g",
        "fat": "10g",
        "keywords": ["masala dosa", "south indian", "breakfast"],
        "difficulty": "Medium",
        "time": "30 minutes",
        "steps": [
            "Prepare potato masala by sautéing mustard seeds, onions, chili, curry leaves, turmeric, and mashed potatoes.",
            "Spread dosa batter on a hot pan and drizzle oil.",
            "Place potato masala in the center and fold the dosa.",
            "Serve hot with chutney and sambar."
        ]
    },

    "aloo paratha": {
        "ingredients": [
            "1 cup whole wheat flour",
            "1 boiled potato, mashed",
            "1/4 tsp cumin powder",
            "1/4 tsp chili powder",
            "Salt to taste",
            "Water to knead dough",
            "1 tsp ghee or oil"
        ],
        "important": "potato",
        "calories": 320,
        "protein": "6g",
        "fat": "10g",
        "keywords": ["aloo paratha", "stuffed roti", "north indian"],
        "difficulty": "Medium",
        "time": "30 minutes",
        "steps": [
            "Prepare dough from wheat flour and water.",
            "Mix mashed potato with spices and salt.",
            "Roll dough, stuff with potato mix, and roll again.",
            "Cook on tawa with ghee or oil until golden on both sides.",
            "Serve with curd or pickle."
        ]
    },

    "poha": {
        "ingredients": [
            "1 cup poha (flattened rice)",
            "1/2 onion, chopped",
            "1 green chili, chopped",
            "1/4 tsp mustard seeds",
            "1/4 tsp turmeric",
            "5-6 curry leaves",
            "1 tbsp oil",
            "Salt to taste",
            "Lemon juice and coriander for garnish"
        ],
        "important": "poha",
        "calories": 280,
        "protein": "5g",
        "fat": "8g",
        "keywords": ["poha", "breakfast", "maharashtrian"],
        "difficulty": "Easy",
        "time": "20 minutes",
        "steps": [
            "Rinse poha and set aside to soften.",
            "Heat oil and add mustard seeds, curry leaves, onions, chili.",
            "Add turmeric and salt, mix well.",
            "Add poha and toss everything together.",
            "Garnish with lemon juice and coriander. Serve hot."
        ]
    },

    "vada": {
        "ingredients": [
            "1 cup urad dal (soaked)",
            "1/2 onion, finely chopped",
            "1 green chili, chopped",
            "1/2 tsp cumin seeds",
            "Salt to taste",
            "Oil for deep frying"
        ],
        "important": "urad dal",
        "calories": 300,
        "protein": "9g",
        "fat": "14g",
        "keywords": ["vada", "south indian", "breakfast"],
        "difficulty": "Hard",
        "time": "40 minutes",
        "steps": [
            "Grind soaked dal into a thick batter.",
            "Mix onion, chili, cumin, and salt into the batter.",
            "Shape into small doughnut-like rounds.",
            "Deep fry until golden and crisp.",
            "Serve with chutney and sambar."
        ]
    },

    "poori with curry": {
        "ingredients": [
            "1 cup whole wheat flour",
            "Water to knead",
            "Oil for frying",
            "For curry: 2 boiled potatoes, onion, spices"
        ],
        "important": "wheat flour",
        "calories": 400,
        "protein": "6g",
        "fat": "16g",
        "keywords": ["poori", "breakfast", "north indian"],
        "difficulty": "Medium",
        "time": "35 minutes",
        "steps": [
            "Make a firm dough with wheat flour and water.",
            "Roll into small circles and deep fry until puffed.",
            "Prepare simple potato curry with sautéed onion and spices.",
            "Serve hot with pooris."
        ]
    },

    "bajji with chutney": {
        "ingredients": [
            "1 cup besan (gram flour)",
            "1/4 tsp turmeric",
            "1/2 tsp red chili powder",
            "1/4 tsp ajwain (optional)",
            "Salt to taste",
            "Water as needed",
            "Vegetables (banana chili, onion, potato slices)",
            "Oil for deep frying",
            "Chutney for serving"
        ],
        "important": "besan",
        "calories": 350,
        "protein": "7g",
        "fat": "18g",
        "keywords": ["bajji", "south indian", "snack"],
        "difficulty": "Medium",
        "time": "25 minutes",
        "steps": [
            "Make a thick batter with besan, spices, salt, and water.",
            "Dip vegetable slices into the batter.",
            "Deep fry until golden brown.",
            "Serve hot with coconut or tomato chutney."
        ]
    },

    "upma": {
        "ingredients": [
            "1 cup rava (semolina)",
            "1 onion, chopped",
            "1 green chili, chopped",
            "1/2 tsp mustard seeds",
            "1/2 tsp urad dal",
            "Few curry leaves",
            "2 cups water",
            "1 tbsp oil or ghee",
            "Salt to taste"
        ],
        "important": "rava",
        "calories": 300,
        "protein": "6g",
        "fat": "10g",
        "keywords": ["upma", "south indian", "breakfast"],
        "difficulty": "Easy",
        "time": "20 minutes",
        "steps": [
            "Roast rava till aromatic and keep aside.",
            "Heat oil, add mustard seeds, urad dal, curry leaves.",
            "Sauté onions and chili, add water and salt.",
            "Bring to boil, slowly add rava while stirring.",
            "Cook until thick and serve hot."
        ]
    },

    "curd rice": {
        "ingredients": [
            "1 cup cooked rice",
            "1/2 cup curd",
            "1/2 tsp mustard seeds",
            "1 green chili, chopped",
            "Few curry leaves",
            "1 tbsp milk (optional)",
            "1 tbsp oil",
            "Salt to taste"
        ],
        "important": "curd",
        "calories": 250,
        "protein": "6g",
        "fat": "7g",
        "keywords": ["curd rice", "south indian", "comfort food"],
        "difficulty": "Easy",
        "time": "15 minutes",
        "steps": [
            "Mash the rice and mix with curd and a little milk.",
            "Prepare tempering with mustard seeds, chili, curry leaves in oil.",
            "Pour the tempering over the rice.",
            "Mix and serve chilled or at room temperature."
        ]
    },

    "veg soup": {
        "ingredients": [
            "1/2 cup chopped vegetables (carrot, beans, cabbage)",
            "2 cups water",
            "1 tsp cornflour (optional)",
            "1/4 tsp black pepper",
            "1/4 tsp salt",
            "1 tsp oil"
        ],
        "important": "vegetables",
        "calories": 120,
        "protein": "3g",
        "fat": "3g",
        "keywords": ["vegetable soup", "healthy", "starter"],
        "difficulty": "Easy",
        "time": "20 minutes",
        "steps": [
            "Heat oil and sauté vegetables lightly.",
            "Add water, salt, and pepper. Simmer till veggies are soft.",
            "Add cornflour slurry if thicker soup is desired.",
            "Cook for 5 more minutes and serve hot."
        ]
    },

    "chicken soup": {
        "ingredients": [
            "1/2 cup shredded cooked chicken",
            "2 cups water or chicken stock",
            "1/4 cup chopped carrot",
            "1/4 tsp black pepper",
            "Salt to taste",
            "1 tsp cornflour (optional)",
            "1 tsp oil"
        ],
        "important": "chicken",
        "calories": 200,
        "protein": "15g",
        "fat": "6g",
        "keywords": ["chicken soup", "starter", "non-veg"],
        "difficulty": "Easy",
        "time": "25 minutes",
        "steps": [
            "Heat oil and sauté carrots lightly.",
            "Add shredded chicken, water or stock, salt, and pepper.",
            "Simmer for 10 minutes.",
            "Add cornflour slurry if desired and cook till thickened.",
            "Serve hot."
        ]
    },

    "noodles": {
        "ingredients": [
            "1 packet of noodles",
            "1/4 cup chopped carrot",
            "1/4 cup chopped capsicum",
            "1/4 onion, sliced",
            "1 tbsp soy sauce",
            "1 tsp chili sauce (optional)",
            "1 tbsp oil",
            "Salt to taste"
        ],
        "important": "noodles",
        "calories": 350,
        "protein": "7g",
        "fat": "10g",
        "keywords": ["noodles", "quick meal", "kids' favorite"],
        "difficulty": "Easy",
        "time": "20 minutes",
        "steps": [
            "Boil noodles and drain.",
            "Heat oil, sauté onions and vegetables.",
            "Add sauces and salt.",
            "Mix in boiled noodles and stir-fry for 2–3 minutes.",
            "Serve hot."
        ]
    },

    "sandwich": {
        "ingredients": [
            "2 slices of bread",
            "2 tbsp chutney or butter",
            "1/4 cucumber, sliced",
            "1/4 tomato, sliced",
            "1/4 onion, sliced",
            "Salt and pepper to taste"
        ],
        "important": "bread",
        "calories": 250,
        "protein": "5g",
        "fat": "8g",
        "keywords": ["sandwich", "snack", "quick"],
        "difficulty": "Easy",
        "time": "10 minutes",
        "steps": [
            "Spread chutney or butter on bread slices.",
            "Place sliced vegetables on one slice.",
            "Sprinkle salt and pepper.",
            "Cover with the other slice and cut in half.",
            "Serve fresh or grill if desired."
        ]
    },

    "pizza": {
        "ingredients": [
            "1 small pizza base",
            "2 tbsp pizza sauce",
            "1/4 cup mozzarella cheese",
            "1/4 cup chopped vegetables (capsicum, onion, tomato)",
            "1/4 tsp chili flakes",
            "1/4 tsp oregano"
        ],
        "important": "pizza base",
        "calories": 400,
        "protein": "12g",
        "fat": "15g",
        "keywords": ["pizza", "snack", "cheesy"],
        "difficulty": "Medium",
        "time": "25 minutes",
        "steps": [
            "Spread pizza sauce over the base.",
            "Top with vegetables and cheese.",
            "Sprinkle chili flakes and oregano.",
            "Bake at 180°C for 10–12 minutes or until cheese melts.",
            "Slice and serve hot."
        ]
    },

    "samosa": {
        "ingredients": [
            "1 cup maida (all-purpose flour)",
            "2 boiled potatoes, mashed",
            "1/2 tsp cumin seeds",
            "1/2 tsp garam masala",
            "1/2 tsp chili powder",
            "1 tbsp oil",
            "Salt to taste",
            "Water to knead dough",
            "Oil for deep frying"
        ],
        "important": "maida",
        "calories": 300,
        "protein": "6g",
        "fat": "15g",
        "keywords": ["samosa", "snack", "fried"],
        "difficulty": "Hard",
        "time": "45 minutes",
        "steps": [
            "Make stiff dough with flour, oil, and water.",
            "Prepare filling with mashed potatoes and spices.",
            "Roll dough into circles, cut in half, and shape into cones.",
            "Fill with potato mixture and seal edges.",
            "Deep fry until golden and serve hot."
        ]
    },

    "rava kesari": {
        "ingredients": [
            "1/2 cup rava (semolina)",
            "1/2 cup sugar",
            "1.5 cups water",
            "2 tbsp ghee",
            "Few cashews and raisins",
            "A pinch of saffron or food color",
            "Cardamom powder (optional)"
        ],
        "important": "rava",
        "calories": 350,
        "protein": "4g",
        "fat": "12g",
        "keywords": ["rava kesari", "dessert", "south indian sweet"],
        "difficulty": "Medium",
        "time": "30 minutes",
        "steps": [
            "Roast rava in ghee and set aside.",
            "Boil water, add color and slowly stir in rava.",
            "Cook until thick, then add sugar and stir well.",
            "Add cardamom, fried cashews, and raisins.",
            "Serve warm or cold."
        ]
    },

    "bread pudding": {
        "ingredients": [
            "4 slices of bread, chopped",
            "1 cup milk",
            "1/4 cup sugar",
            "1 egg",
            "1/2 tsp vanilla essence",
            "2 tbsp raisins (optional)",
            "1 tbsp butter"
        ],
        "important": "bread",
        "calories": 300,
        "protein": "7g",
        "fat": "10g",
        "keywords": ["bread pudding", "dessert", "easy sweet"],
        "difficulty": "Easy",
        "time": "40 minutes",
        "steps": [
            "Preheat oven to 180°C.",
            "Whisk milk, egg, sugar, and vanilla together.",
            "Place bread pieces in a greased dish and pour the mixture over.",
            "Add raisins on top, dot with butter.",
            "Bake for 30 minutes or until golden.",
            "Serve warm or chilled."
        ]
    },

    "vada pav": {
        "ingredients": [
            "4 pav buns",
            "2 boiled potatoes, mashed",
            "1/2 tsp turmeric",
            "1/2 tsp mustard seeds",
            "1 green chili, chopped",
            "Few curry leaves",
            "1 cup besan (gram flour)",
            "Salt to taste",
            "Oil for frying",
            "Dry garlic chutney (optional)"
        ],
        "important": "potato",
        "calories": 380,
        "protein": "7g",
        "fat": "18g",
        "keywords": ["vada pav", "mumbai street food", "snack"],
        "difficulty": "Medium",
        "time": "35 minutes",
        "steps": [
            "Prepare potato masala with turmeric, mustard seeds, chili, curry leaves.",
            "Make besan batter with salt and water.",
            "Form potato balls, dip in batter and deep fry.",
            "Slit pav buns, place vada inside with chutney.",
            "Serve hot."
        ]
    },

    "kheer": {
        "ingredients": [
            "1/4 cup rice",
            "1/2 liter milk",
            "1/4 cup sugar",
            "4–5 cashews",
            "4–5 raisins",
            "1/4 tsp cardamom powder",
            "1 tsp ghee"
        ],
        "important": "rice",
        "calories": 280,
        "protein": "6g",
        "fat": "10g",
        "keywords": ["kheer", "dessert", "sweet rice pudding"],
        "difficulty": "Easy",
        "time": "40 minutes",
        "steps": [
            "Cook rice in milk on low flame until soft and thick.",
            "Add sugar and stir continuously.",
            "In ghee, fry cashews and raisins, then add to kheer.",
            "Add cardamom and serve warm or cold."
        ]
    },

    "gulab jamun": {
        "ingredients": [
            "1 cup milk powder",
            "1/4 cup all-purpose flour",
            "1/4 tsp baking soda",
            "2 tbsp ghee",
            "Milk as needed (around 1/4 cup)",
            "Oil or ghee for frying",
            "1 cup sugar",
            "1/2 cup water",
            "Cardamom and rose water (optional)"
        ],
        "important": "milk powder",
        "calories": 400,
        "protein": "7g",
        "fat": "20g",
        "keywords": ["gulab jamun", "sweet", "dessert"],
        "difficulty": "Medium",
        "time": "45 minutes",
        "steps": [
            "Make dough with milk powder, flour, soda, ghee, and milk.",
            "Form smooth balls and fry on low heat until golden.",
            "Prepare sugar syrup with sugar, water, and cardamom.",
            "Soak the fried jamuns in warm syrup for at least 1 hour.",
            "Serve warm or chilled."
        ]
    },

    "pongal": {
        "ingredients": [
            "1/2 cup rice",
            "1/4 cup moong dal",
            "1/2 tsp cumin seeds",
            "1/2 tsp black pepper (whole or crushed)",
            "1 tbsp ghee",
            "Cashews (optional)",
            "Few curry leaves",
            "Salt to taste",
            "3 cups water"
        ],
        "important": "rice and moong dal",
        "calories": 350,
        "protein": "8g",
        "fat": "10g",
        "keywords": ["pongal", "south indian", "comfort food"],
        "difficulty": "Easy",
        "time": "30 minutes",
        "steps": [
            "Dry roast moong dal lightly.",
            "Cook rice and dal together with water until soft.",
            "In ghee, fry cumin, pepper, curry leaves, and cashews.",
            "Add tempering to cooked pongal and mix well.",
            "Serve hot with chutney or sambar."
        ]
    },

    "lassi": {
        "ingredients": [
            "1 cup curd (yogurt)",
            "1/2 cup chilled water",
            "2 tsp sugar (adjust to taste)",
            "A pinch of cardamom powder",
            "Optional: chopped nuts or saffron for garnish"
        ],
        "important": "curd",
        "calories": 180,
        "protein": "6g",
        "fat": "5g",
        "keywords": ["lassi", "drink", "summer"],
        "difficulty": "Easy",
        "time": "5 minutes",
        "steps": [
            "Blend curd, water, sugar, and cardamom until smooth.",
            "Pour into glasses and chill.",
            "Garnish with nuts or saffron and serve cold."
        ]
    },

    "dal makhani": {
        "ingredients": [
            "1/2 cup whole urad dal",
            "2 tbsp rajma (kidney beans)",
            "1 onion, chopped",
            "1 tomato, chopped",
            "1 tsp ginger-garlic paste",
            "1/4 tsp turmeric",
            "1/2 tsp chili powder",
            "1/2 tsp garam masala",
            "2 tbsp cream",
            "1 tbsp butter or ghee",
            "Salt to taste"
        ],
        "important": "urad dal",
        "calories": 400,
        "protein": "12g",
        "fat": "18g",
        "keywords": ["dal makhani", "punjabi", "rich dal"],
        "difficulty": "Medium",
        "time": "1 hour",
        "steps": [
            "Soak dal and rajma overnight and pressure cook until soft.",
            "Sauté onions, tomatoes, and spices in butter.",
            "Add cooked dal and simmer for 20 minutes.",
            "Add cream and garam masala, mix well.",
            "Serve hot with roti or rice."
        ]
    },

    "chaat": {
        "ingredients": [
            "1 boiled potato, chopped",
            "1/2 cup boiled chickpeas",
            "1/4 onion, chopped",
            "1/4 tomato, chopped",
            "2 tbsp curd",
            "2 tbsp tamarind chutney",
            "1 tsp green chutney",
            "Chaat masala, salt, red chili powder to taste",
            "Sev for topping",
            "Coriander for garnish"
        ],
        "important": "potato and chutneys",
        "calories": 280,
        "protein": "6g",
        "fat": "10g",
        "keywords": ["chaat", "snack", "street food"],
        "difficulty": "Easy",
        "time": "15 minutes",
        "steps": [
            "Mix potatoes, chickpeas, onion, and tomato in a bowl.",
            "Add chutneys, spices, and curd.",
            "Toss gently and top with sev and coriander.",
            "Serve immediately."
        ]
    },

    "palak paneer": {
        "ingredients": [
            "1 cup spinach (palak), blanched and pureed",
            "1/2 cup paneer cubes",
            "1 onion, chopped",
            "1 tomato, chopped",
            "1 tsp ginger-garlic paste",
            "1/2 tsp cumin seeds",
            "1/4 tsp turmeric",
            "1/2 tsp garam masala",
            "1 tbsp cream (optional)",
            "1 tbsp oil or ghee",
            "Salt to taste"
        ],
        "important": "spinach and paneer",
        "calories": 320,
        "protein": "12g",
        "fat": "16g",
        "keywords": ["palak paneer", "green curry", "vegetarian"],
        "difficulty": "Medium",
        "time": "30 minutes",
        "steps": [
            "Sauté cumin, onions, and ginger-garlic paste in oil.",
            "Add tomatoes, cook until soft.",
            "Add spinach puree, spices, and simmer.",
            "Add paneer and cream, cook 5 more minutes.",
            "Serve hot with roti or naan."
        ]
    },

    "butter naan": {
        "ingredients": [
            "1 cup all-purpose flour (maida)",
            "2 tbsp curd",
            "1/4 tsp baking powder",
            "1/4 tsp baking soda",
            "Salt to taste",
            "Water to knead",
            "Butter for brushing",
            "Optional: chopped coriander"
        ],
        "important": "maida",
        "calories": 250,
        "protein": "6g",
        "fat": "9g",
        "keywords": ["naan", "indian bread", "tandoori"],
        "difficulty": "Medium",
        "time": "2 hours (includes resting)",
        "steps": [
            "Mix flour, baking soda, baking powder, salt, and curd.",
            "Knead into a soft dough and rest for 1 hour.",
            "Roll out and cook on hot tawa or oven.",
            "Brush with butter and serve hot."
        ]
    },

    "fish curry (south indian)": {
        "ingredients": [
            "250g fish pieces",
            "1 onion, chopped",
            "1 tomato, chopped",
            "1 tsp ginger-garlic paste",
            "1/2 tsp mustard seeds",
            "1/2 tsp turmeric",
            "1 tsp red chili powder",
            "1/2 tsp coriander powder",
            "1/2 tsp fenugreek seeds",
            "Tamarind extract (from lemon-sized ball)",
            "2 tbsp oil",
            "Salt to taste",
            "Few curry leaves"
        ],
        "important": "fish",
        "calories": 350,
        "protein": "25g",
        "fat": "18g",
        "keywords": ["fish curry", "south indian", "non-veg curry"],
        "difficulty": "Medium",
        "time": "40 minutes",
        "steps": [
            "Heat oil, splutter mustard and fenugreek seeds.",
            "Sauté onions, curry leaves, then ginger-garlic paste and tomatoes.",
            "Add spices and cook well.",
            "Add tamarind extract and some water, bring to a boil.",
            "Add fish pieces and simmer gently until cooked.",
            "Serve hot with rice."
        ]
    },

    "kichidi": {
        "ingredients": [
            "1/2 cup rice",
            "1/4 cup moong dal",
            "1/4 tsp turmeric",
            "1 tsp ghee",
            "1/2 tsp cumin seeds",
            "Few curry leaves",
            "1 green chili (optional)",
            "Salt to taste",
            "3 cups water"
        ],
        "important": "rice and dal",
        "calories": 300,
        "protein": "8g",
        "fat": "6g",
        "keywords": ["kichidi", "comfort food", "light meal"],
        "difficulty": "Easy",
        "time": "30 minutes",
        "steps": [
            "Wash rice and dal together and set aside.",
            "In a cooker, heat ghee, splutter cumin and curry leaves.",
            "Add chili and sauté briefly.",
            "Add rice, dal, turmeric, salt, and water.",
            "Pressure cook for 3 whistles.",
            "Serve hot with ghee or pickle."
        ]
    }
}

# === Chatbot State ===
conversation_state = {
    "selected_recipe": None,
    "awaiting_ingredient_input": False,
    "awaiting_steps_confirmation": False,
    "last_ingredients": []
}

# === Helper Functions ===
def reset_chat():
    conversation_state["selected_recipe"] = None
    conversation_state["awaiting_ingredient_input"] = False
    conversation_state["awaiting_steps_confirmation"] = False
    conversation_state["last_ingredients"] = []
    result_box.delete("1.0", tk.END)
    result_box.insert(tk.END, "Bot: Let's start over! What would you like to cook today?\n", "bot")

def match_recipe_name(user_input):
    user_input = user_input.lower().strip()

    # First check for exact match
    if user_input in recipes:
        return user_input

    # Fallback to keyword-based matching
    for recipe, data in recipes.items():
        if any(keyword in user_input for keyword in data.get("keywords", [])):
            return recipe

    return None

def chatbot_response():
    user_input = entry.get().strip().lower()
    result_box.insert(tk.END, f"\nYou: {user_input}\n", "user")

    if user_input in ["exit", "bye"]:
        result_box.insert(tk.END, "Bot: Bye! Happy cooking! 🍳\n", "bot")

    elif user_input == "hi":
        result_box.insert(tk.END, "Bot: I can help you cook! Ask me what to make, or type 'exit' to leave.\n", "bot")

    elif conversation_state["awaiting_steps_confirmation"] and user_input == "yes":
        recipe_name = conversation_state["selected_recipe"]
        info = recipes.get(recipe_name)
        result_box.insert(tk.END, f"\n👩‍🍳 Here's how to make {recipe_name.title()} ({info['calories']} kcal, {info['protein']} protein, {info['fat']} fat):\n", "header")
        result_box.insert(tk.END, f"🕒 Time: {info['time']}\n", "header")
        for step in info["steps"]:
            result_box.insert(tk.END, f"- {step}\n", "steps")
        conversation_state["awaiting_steps_confirmation"] = False

    else:
        matched_name = match_recipe_name(user_input)
        if matched_name:
            info = recipes[matched_name]
            conversation_state["selected_recipe"] = matched_name
            conversation_state["awaiting_steps_confirmation"] = True
            result_box.insert(tk.END, f"\n📝 Ingredients for {matched_name.title()} ({info['calories']} kcal, {info['protein']} protein, {info['fat']} fat):\n", "header")
            for ing in info["ingredients"]:
                result_box.insert(tk.END, f"- {ing}\n")
            result_box.insert(tk.END, f"🕒 Time: {info['time']}\n", "header")
            result_box.insert(tk.END, "Bot: Want the recipe steps? (yes/no)\n", "bot")
        else:
            result_box.insert(tk.END, "Bot: I'm not sure how to respond to that. Try asking for a recipe by name.\n", "bot")

    entry.delete(0, tk.END)

# === GUI ===
root = tk.Tk()
root.title("Cooking Chatbot 🍳")
root.geometry("600x500")
root.configure(bg="#f9f6f0")

label = tk.Label(root, text="Talk to the Cooking Bot:", bg="#f9f6f0", fg="#333", font=("Helvetica", 12))
label.pack(pady=10)

entry = tk.Entry(root, width=60, font=("Helvetica", 11))
entry.pack(pady=5)
entry.bind("<Return>", lambda event: chatbot_response())

btn_frame = tk.Frame(root, bg="#f9f6f0")
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="Send", command=chatbot_response, bg="#4caf50", fg="white", font=("Helvetica", 10)).grid(row=0, column=0, padx=5)
tk.Button(btn_frame, text="Restart", command=reset_chat, bg="#f44336", fg="white", font=("Helvetica", 10)).grid(row=0, column=1, padx=5)

# Filters (optional; no need to modify unless using calorie filters)
def show_low_cal():
    result_box.delete("1.0", tk.END)
    response = "\n🥗 Low-Calorie Recipes (≤ 300 kcal):\n"
    found = False
    for name, info in recipes.items():
        if info.get("calories", 1000) <= 300:
            response += f"- {name.title()} ({info['calories']} kcal)\n"
            found = True
    if not found:
        response += "No recipes match this criteria."
    result_box.insert(tk.END, response, "bot")

def show_high_protein():
    result_box.delete("1.0", tk.END)
    response = "\n💪 High-Protein Recipes (≥ 10g):\n"
    found = False
    for name, info in recipes.items():
        protein = int(info.get("protein", "0g").replace("g", ""))
        if protein >= 10:
            response += f"- {name.title()} ({protein}g protein)\n"
            found = True
    if not found:
        response += "No recipes match this criteria."
    result_box.insert(tk.END, response, "bot")

def show_health_combo():
    result_box.delete("1.0", tk.END)
    response = "\n🥗💪 Healthy Combo (Low Calorie & High Protein):\n"
    found = False
    for name, info in recipes.items():
        cal = info.get("calories", 1000)
        protein = int(info.get("protein", "0g").replace("g", ""))
        if cal <= 300 and protein >= 6:
            response += f"- {name.title()} ({cal} kcal, {protein}g protein)\n"
            found = True
    if not found:
        response += "No recipes match this criteria."
    result_box.insert(tk.END, response, "bot")

tk.Button(btn_frame, text="Low Calorie", command=show_low_cal, bg="#81c784", font=("Helvetica", 9)).grid(row=0, column=2, padx=5)
tk.Button(btn_frame, text="High Protein", command=show_high_protein, bg="#64b5f6", font=("Helvetica", 9)).grid(row=0, column=3, padx=5)
tk.Button(btn_frame, text="Healthy Combo", command=show_health_combo, bg="#ffd54f", font=("Helvetica", 9)).grid(row=0, column=4, padx=5)

result_box = tk.Text(root, height=20, width=70, wrap="word", font=("Courier New", 10))
result_box.pack(pady=10)

result_box.tag_config("user", foreground="#000000", font=("Helvetica", 10, "italic"))
result_box.tag_config("bot", foreground="#3333cc", font=("Helvetica", 10))
result_box.tag_config("header", foreground="#673ab7", font=("Helvetica", 11, "bold"))
result_box.tag_config("steps", foreground="#455a64")

root.mainloop()