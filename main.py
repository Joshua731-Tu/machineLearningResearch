import random

# ----- PARAMETERS -----
POP_SIZE = 6       # how many designs per generation
NUM_LAYERS = 4     # number of "layers" in each design
GENERATIONS = 5    # number of generations
MUTATION_RATE = 0.2

# ----- TARGET -----
# Suppose the "ideal" design is [5, 5, 5, 5]
TARGET = [5]*NUM_LAYERS

# ----- MERIT FUNCTION -----
# This is grabbed from the equation in the paepr
def merit(design):
    # lower = better
    return sum(abs(design[i] - TARGET[i]) for i in range(NUM_LAYERS))

# ----- STEP 1: GENERATE POPULATION -----
def random_design():
    return [random.randint(0, 10) for _ in range(NUM_LAYERS)]

def initialize_population():
    return [random_design() for _ in range(POP_SIZE)]

# ----- STEP 2: CROSSOVER -----
# This makes the children, breaks the layer from first layer and then the second layer and adds them together
def crossover(p1, p2):
    point = random.randint(1, NUM_LAYERS-1)
    child1 = p1[:point] + p2[point:]
    child2 = p2[:point] + p1[point:]
    return child1, child2

# ----- STEP 3: MUTATION -----
#Given a 20% change to mutate the design, and change it slightly
def mutate(design):
    if random.random() < MUTATION_RATE:
        i = random.randrange(NUM_LAYERS)
        design[i] = random.randint(0, 10)
    return design

# ----- STEP 4: RESELECTION -----
# calls on merit to see how close it is to the original design
def select(pop):
    scored = sorted(pop, key=merit)
    return scored[:POP_SIZE]

# ----- STEP 5: REFINEMENT (LOCAL SEARCH) -----
def refine(design):
    # move each value one step closer to target
    # fine tunes the values to become closer to the target
    return [x + 1 if x < t else x - 1 if x > t else x
            for x, t in zip(design, TARGET)]

# ----- MAIN LOOP -----
def memetic_algorithm():
    population = initialize_population()
    for g in range(GENERATIONS):
        print(f"\nGeneration {g+1}")
        # crossover
        children = []
        for i in range(0, POP_SIZE, 2):
            c1, c2 = crossover(population[i], population[(i+1) % POP_SIZE])
            children.extend([c1, c2])
        # mutation
        children = [mutate(c) for c in children]
        # combine + reselection
        population.extend(children)
        population = select(population)
        # refine best design
        population[0] = refine(population[0])
        print(" Best design:", population[0], " Merit:", merit(population[0]))
    return population[0]

best = memetic_algorithm()
print("\nFinal Best Design:", best)
