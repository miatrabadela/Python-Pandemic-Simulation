import random
import string

# =========================================================
# CONTINENT DATA
# =========================================================

predictors = [
    {"continent": "North America", "population": 621_000_000, "sqmiles": 9_500_000,  "city_density": 1.25, "suburb_density": 1.00},
    {"continent": "South America", "population": 440_000_000, "sqmiles": 6_900_000,  "city_density": 1.20, "suburb_density": 0.95},
    {"continent": "Europe",        "population": 744_000_000, "sqmiles": 4_000_000,  "city_density": 1.30, "suburb_density": 1.00},
    {"continent": "Asia",          "population": 5_000_000_000, "sqmiles": 17_200_000, "city_density": 1.35, "suburb_density": 1.05},
    {"continent": "Australia",     "population": 27_000_000,  "sqmiles": 3_000_000,  "city_density": 1.15, "suburb_density": 0.95},
    {"continent": "Africa",        "population": 1_500_000_000, "sqmiles": 11_700_000, "city_density": 1.25, "suburb_density": 1.00},
    {"continent": "Antarctica",    "population": 3_000,       "sqmiles": 14_200_000, "city_density": 1.00, "suburb_density": 1.00},
]

# =========================================================
# JOBS & TRAVEL OPTIONS
# =========================================================

UNIVERSAL_JOBS = [
    "Work at the school",
    "Work at the coffee shop",
    "Work at the airport",
    "Work at the library",
    "Work at the museum",
]

CONTINENT_UNIQUE_JOB = {
    "North America": "National Park Ranger",
    "South America": "Rainforest Eco-Tour Guide",
    "Europe": "Rail Station Operations Assistant",
    "Asia": "Night Market Vendor",
    "Australia": "Reef Conservation Volunteer",
    "Africa": "Safari Lodge Staff",
    "Antarctica": "Research Station Technician",
}

CONTINENT_TRAVEL_OPTIONS = {
    "North America": ["Car", "Bus", "Train", "Bike", "Walk"],
    "South America": ["Car", "Bus", "Bike", "Walk"],
    "Europe":        ["Car", "Bus", "Train", "Bike", "Walk"],
    "Asia":          ["Car", "Bus", "Train", "Bike", "Walk"],
    "Australia":     ["Car", "Bus", "Train", "Bike", "Walk"],
    "Africa":        ["Car", "Bus", "Bike", "Walk"],
    "Antarctica":    ["Walk"],
}

def get_job_options(continent):
    if continent == "Antarctica":
        return ["Research Station Technician"]
    return UNIVERSAL_JOBS + [CONTINENT_UNIQUE_JOB[continent]]

def get_travel_options(continent):
    return CONTINENT_TRAVEL_OPTIONS[continent]

# =========================================================
# USER CLASS
# =========================================================

class User:
    def __init__(self, continent, residency, job, travel):
        self.continent = continent
        self.residency = residency
        self.job = job
        self.travel = travel

# =========================================================
# DISEASE SETUP
# =========================================================

DISEASE_NAME = "Linux"

def initialize_world():
    world = {}
    for continent in predictors:
        world[continent["continent"]] = {
            "population": continent["population"],
            "sqmiles": continent["sqmiles"],
            "infected_total": 0,
            "new_today": 0,
        }

    origin = random.choice(predictors)
    origin_name = origin["continent"]
    initial_infected = int(origin["population"] * 0.10)

    world[origin_name]["infected_total"] = initial_infected
    world[origin_name]["new_today"] = initial_infected

    return world, origin_name

# =========================================================
# MENU SYSTEM
# =========================================================


#**************************************************************
def prompt_menu(title, options):
    letters = list(string.ascii_uppercase)
    mapping = {letters[i]: options[i] for i in range(len(options))}

    while True:
        print(f"\n{title}")
        for k, v in mapping.items():
            print(f"{k}) {v}")

        choice = input("Enter choice (or type 'quit'): ").strip()

        if choice.lower() == "quit":
            print("Simulation terminated by user.")
            exit()
        else:
            choice = choice.upper()
        if choice in mapping:
            return mapping[choice]

        print("Invalid choice. Please try again.")
#**************************************************************

# =========================================================
# RISK MODEL
# =========================================================

BASE_EXPOSURE = 0.006
MASK_REDUCTION = 0.30

JOB_MULT = {
    "Work at the school": 1.05,
    "Work at the coffee shop": 1.15,
    "Work at the airport": 1.30,
    "Work at the library": 1.00,
    "Work at the museum": 1.05,
    "National Park Ranger": 0.90,
    "Rainforest Eco-Tour Guide": 1.10,
    "Rail Station Operations Assistant": 1.25,
    "Night Market Vendor": 1.25,
    "Reef Conservation Volunteer": 0.90,
    "Safari Lodge Staff": 1.10,
    "Research Station Technician": 0.80,
}

TRAVEL_MULT = {
    "Walk": 0.85,
    "Bike": 0.90,
    "Car": 1.00,
    "Bus": 1.35,
    "Train": 1.45,
}

ACTIVITY_MULT = {
    "Stay home": 0.70,
    "Grocery store": 1.10,
    "Movies": 1.20,
    "Concert": 1.60,
    "Hiking": 0.85,
    "Beach": 0.95,
}


#**************************************************************
def get_density_multiplier(continent, residency):
    for continent in predictors:
        if continent["continent"] == continent:
            return continent["city_density"] if residency == "City" else continent["suburb_density"]
    return 1.0
#**************************************************************



def calculate_daily_risk(user, activity, wore_mask):
    density_mult = get_density_multiplier(user.continent, user.residency)
    job_mult = JOB_MULT[user.job]
    travel_mult = TRAVEL_MULT[user.travel]
    activity_mult = ACTIVITY_MULT[activity]

    risk = BASE_EXPOSURE * density_mult * job_mult * travel_mult * activity_mult

    if wore_mask:
        risk *= (1 - MASK_REDUCTION)

#**************************************************************
    return max(0.0001, min(risk, 0.35))
#**************************************************************


# =========================================================
# WORLD SPREAD MODEL
# =========================================================

def simulate_day(world):
    base_growth = 0.03
    k = 200 #**************************************************************

    for continent in predictors:
        name = continent["continent"]
        pop = world[name]["population"]
        area = world[name]["sqmiles"]
        infected = world[name]["infected_total"]

        world[name]["new_today"] = 0

        if infected == 0:
            continue

        density = pop / area
        density_factor = 0.6 + 0.4 * (density / (density + k))

        susceptible = pop - infected 
        new_cases = int(infected * base_growth * density_factor)
        new_cases = min(new_cases, susceptible)

        world[name]["new_today"] = new_cases
        world[name]["infected_total"] += new_cases

# =========================================================
# MAIN SIMULATION
# =========================================================

def run_simulation():

    continents = [continent["continent"] for continent in predictors]
    user_continent = prompt_menu("Choose your continent:", continents)

    residency = prompt_menu("Choose where you live:", ["City", "Suburbs"])
    job = prompt_menu("Choose your job:", get_job_options(user_continent))
    travel = prompt_menu("Choose your travel method:", get_travel_options(user_continent))

    user = User(user_continent, residency, job, travel)

    world, origin = initialize_world()
    print(f"\nBREAKING NEWS: {DISEASE_NAME} has appeared in {origin}!")

    for day in range(1, 8):
        simulate_day(world)

        uc = user.continent
        print(f"\nDAY {day} NEWS: {world[uc]['new_today']:,} new cases in {uc}.")
        print(f"Total infected: {world[uc]['infected_total']:,}")

        activity = prompt_menu(
            "Choose today's activity:",
            ["Stay home", "Grocery store", "Movies", "Concert", "Hiking", "Beach"]
        )

        mask_choice = prompt_menu("Wear a mask?", ["Yes", "No"])
        wore_mask = mask_choice == "Yes"

        risk = calculate_daily_risk(user, activity, wore_mask)
        print("Your risk today: " + str(risk * 100) + "%")

        if random.random() < risk:
            print(f"\nYou contracted {DISEASE_NAME} on Day {day}. Simulation ended.")
            return

        print("You did not contract the virus today.")

    print("\nYou survived 7 days without infection.")


run_simulation()
