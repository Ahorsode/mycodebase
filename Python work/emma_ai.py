class PotionIngredient:
    def _init_(self, name, temperature_sensitivity, volatility):
        """
        Initialize a potion ingredient with its unique properties
        
        :param name: Name of the ingredient
        :param temperature_sensitivity: How sensitive the ingredient is to temperature
        :param volatility: How easily the ingredient can cause reactions
        """
        self.name = name
        self.temperature_sensitivity = temperature_sensitivity
        self.volatility = volatility

class PotionMixer:
    def _init_(self):
        """
        Initialize the potion mixing setup
        """
        self.ingredients = []
        self.current_temperature = 0
        self.stability_score = 100

    def add_ingredient(self, ingredient):
        """
        Add an ingredient to the potion
        
        :param ingredient: PotionIngredient to be added
        """
        self.ingredients.append(ingredient)
        # Adjust temperature based on ingredient
        self.current_temperature += ingredient.temperature_sensitivity
        # Reduce stability based on ingredient's volatility
        self.stability_score -= ingredient.volatility

    def check_temperature_stability(self):
        """
        Check the potion's temperature and provide a stability warning
        
        :return: Stability message
        """
        if self.current_temperature > 100:
            return "Potion will explode!"
        elif self.current_temperature < 0:
            return "Potion will freeze!"
        else:
            return "Potion is stable."

    def brew_potion(self):
        """
        Simulate the potion brewing process
        
        :return: Final potion status
        """
        # Mix ingredients
        print("Brewing magical potion...")
        for ingredient in self.ingredients:
            print(f"Adding {ingredient.name}")
        
        # Check temperature
        temperature_status = self.check_temperature_stability()
        
        # Check overall stability
        if self.stability_score < 50:
            print("Warning: Potion is highly unstable!")
        
        return f"Potion Brewing Complete\nTemperature: {self.current_temperature} degrees\nTemperature Status: {temperature_status}\nStability Score: {self.stability_score}"

# Create magical ingredients
dragon_scale = PotionIngredient("Dragon Scale", 120, 40)
moonlight_essence = PotionIngredient("Moonlight Essence", -20, 20)
phoenix_tear = PotionIngredient("Phoenix Tear", 50, 10)
frost_crystal = PotionIngredient("Frost Crystal", -50, 30)

# Create potion mixer
merlo_potion = PotionMixer()

# Add ingredients
merlo_potion.add_ingredient(dragon_scale)
merlo_potion.add_ingredient(moonlight_essence)
merlo_potion.add_ingredient(phoenix_tear)
merlo_potion.add_ingredient(frost_crystal)

# Brew the potion
print(merlo_potion.brew_potion())
