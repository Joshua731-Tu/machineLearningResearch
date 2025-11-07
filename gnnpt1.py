import random
import tidy3d as td

td.config.api_key = "VudiZ3JaUdIgxnOQoIsE0HcLNPtPPzAIOHyOwKM1MVXlEvms"

# ----- PARAMETERS -----
POP_SIZE = 6       # how many designs per generation
NUM_LAYERS = 4     # number of "layers" in each design
GENERATIONS = 5    # number of generations
MUTATION_RATE = 0.2

# ----- TARGET -----
# Suppose the "ideal" design is [5, 5, 5, 5]
TARGET = [5]*NUM_LAYERS

# ----- MERIT FUNCTION -----
def merit(design):
    # Scale design into thickness values (µm)
    thicknesses = [d * 0.1 for d in design]

    # Pretend each design builds a multilayer structure in Tidy3D
    si = td.Medium(permittivity=12.0)
    structures = [
        td.Structure(
            geometry=td.Box(size=(1, 1, t), center=(0, 0, i + t/2)),
            medium=si
        )
        for i, t in enumerate(thicknesses)
    ]

    # Create a tiny placeholder sim (not run yet)
    sim = td.Simulation(
        size=(1, 1, sum(thicknesses) + 1.0),
        grid_spec=td.GridSpec.auto(min_steps_per_wvl=10),
        run_time=1e-12,
        structures=structures
    )

    # For now: just return distance to target
    return sum(abs(d - t) for d, t in zip(design, TARGET))

# ----- STEP 1: GENERATE POPULATION -----
def random_design():
    return [random.randint(0, 10) for _ in range(NUM_LAYERS)]

def initialize_population():
    return [random_design() for _ in range(POP_SIZE)]

# ----- STEP 2: CROSSOVER -----
def crossover(p1, p2):
    point = random.randint(1, NUM_LAYERS-1)
    child1 = p1[:point] + p2[point:]
    child2 = p2[:point] + p1[point:]
    return child1, child2

# ----- STEP 3: MUTATION -----
def mutate(design):
    if random.random() < MUTATION_RATE:
        i = random.randrange(NUM_LAYERS)
        design[i] = random.randint(0, 10)
    return design

# ----- STEP 4: RESELECTION -----
def select(pop):
    scored = sorted(pop, key=merit)
    return scored[:POP_SIZE]

# ----- STEP 5: REFINEMENT -----
def refine(design):
    return [x + 1 if x < t else x - 1 if x > t else x
            for x, t in zip(design, TARGET)]

# ----- MAIN LOOP -----
def memetic_algorithm():
    population = initialize_population()
    for g in range(GENERATIONS):
        print(f"\nGeneration {g+1}")
        children = []
        for i in range(0, POP_SIZE, 2):
            c1, c2 = crossover(population[i], population[(i+1) % POP_SIZE])
            children.extend([c1, c2])
        children = [mutate(c) for c in children]
        population.extend(children)
        population = select(population)
        population[0] = refine(population[0])
        print(" Best design:", population[0], " Merit:", merit(population[0]))
    return population[0]

best = memetic_algorithm()
print("\nFinal Best Design:", best)
