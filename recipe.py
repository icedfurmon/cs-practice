filename = input("Enter the recipe filename: ")
try:
    with open(filename,"r") as recipe_file:
        # flags start
        ingredients=[]
        ingredients_in= False
        for line in recipe_file:
            if "Ingredients" in line:
                ingredients_in=True
                continue
            elif "Procedure" in line:
                break
        # flags here stop
            elif ingredients_in:
                name, grams=line.strip().split(";")
                grams=float(grams)
                ingredients.append((name,grams))
               
except FileNotFoundError:
    print("File is not found")

with open("food.txt","r") as food_file:
    food_data={}
    for line in food_file:
        name, cost, cal=line.strip().split(";")
        cost=float(cost)
        cal=float(cal)
        food_data[name]={"cost":cost,"cal":cal}
    total_cost=0
    total_cal=0
    for name, grams in ingredients:
        if name in food_data:
            per_kg_cost=food_data[name]["cost"]
            per_kg_cal=food_data[name]["cal"]
            cost= (grams/1000)*per_kg_cost
            cal= (grams/1000)*per_kg_cal
            total_cal+=cal
            total_cost+=cost
        else:
            print(f"⚠️ Ingredient {name} is not in the food data")
print("\nIngredients:")
for name, grams in ingredients:
    print(f"{name} - {grams}")
print(f"\nNumber of ingredients: {len(ingredients)}")
print(f"\nRecipe cost: {total_cost:.2f}")
print(f"\nRecipe calories: {total_cal:.2f}")