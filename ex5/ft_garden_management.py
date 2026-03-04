class GardenError(Exception):
    """Custom exception for garden errors."""
    pass


class PlantError(GardenError):
    """Custom exception for plant-related errors."""
    pass


class WaterError(GardenError):
    """Custom exception for water-related errors."""
    pass


class Plant:
    """Represents a plant with a name, water level, and sunlight hours."""
    def __init__(self, name: str, water: int, sunlight: int) -> None:
        self.name: str = name
        self.water: int = water
        self.sunlight: int = sunlight


class GardenManager:
    """Manages plants and watering in a garden."""
    def __init__(self, tank_level: int) -> None:
        """Initialize the garden manager with a water tank level."""
        self.plants: list[Plant] = []
        self.tank_level: int = tank_level

    def add_plant(self, plant: Plant) -> None:
        """Add a plant to the garden, raising PlantError for invalid."""
        try:
            if plant.name is None or plant.name.strip() == "":
                msg = "Error adding plant: Plant name cannot be empty!"
                raise PlantError(msg)
            self.plants.append(plant)
            print(f"Added {plant.name} successfully")
        except PlantError as e:
            print(e)

    def water_plant(self) -> None:
        """Water all plants in the garden, ensuring cleanup occurs."""
        try:
            print("Opening watering system")
            for plant in self.plants:
                print(f"Watering {plant.name} - success")
        finally:
            print("Closing watering system (cleanup)")

    def check_health(self) -> None:
        """Check the health of all plants and raise errors for invalid."""
        for plant in self.plants:
            try:
                if plant.name is None or plant.name.strip() == "":
                    raise ValueError("Error: Plant name cannot be empty!\n")
                if plant.water > 10:
                    msg = f"Error: Water level {plant.water} is too high"
                    raise ValueError(f"{msg} (max 10)\n")
                if plant.water <= 0:
                    msg = f"Error: Water level {plant.water} is too low"
                    raise ValueError(f"{msg} (min 2)\n")
                if plant.sunlight < 2:
                    msg = f"Error: Sunlight hours {plant.sunlight} is too"
                    raise ValueError(f"{msg} low (min 2)\n")
                if plant.sunlight > 12:
                    msg = f"Error: Sunlight hours {plant.sunlight} is too"
                    raise ValueError(f"{msg} high (max 12)\n")
                w = plant.water
                s = plant.sunlight
                print(f"{plant.name}: healthy (water: {w}, sun: {s})")
            except ValueError as e:
                print(e)

    def check_tank_level(self) -> None:
        """Check the water tank level, raising GardenError if too low."""
        try:
            if self.tank_level <= 0:
                raise GardenError("Not enough water in tank")
        except GardenError as e:
            print(f"Caught GardenError: {e}")
        finally:
            print("System recovered and continuing...")


print("=== Garden Management System ===\n")
my_garden = GardenManager(10)

print("Adding plants to garden...")
tomato = Plant("Tomato", 5, 8)
lettuce = Plant("Lettuce", 14, 5)
my_garden.add_plant(tomato)
my_garden.add_plant(lettuce)
my_garden.add_plant(Plant("", 10, 6))
print("")

print("Watering plants...")
my_garden.water_plant()

print("\nChecking plant health...")
my_garden.check_health()

my_garden.tank_level = 0
print("Testing error recovery...")
my_garden.check_tank_level()

print("\nGarden management system test complete!")
