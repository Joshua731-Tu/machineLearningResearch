import random
#library for memetic algorithms and FDTD library

# ====== GA PARAMS ======
POP_SIZE = 8
GENERATIONS = 20
MUTATION_RATE = 0.25

# How many layers (e.g., A, B, C)
NUM_LAYERS = 3

ABS_VALUES = [
    # Layer 0 
    [85, 88, 90, 92, 87, 89, 91, 93, 86, 90, 94],
    # Layer 1
    [80, 82, 84, 86, 88, 90, 85, 87, 89, 91, 92],
    # Layer 2 
    [78, 81, 83, 85, 88, 90, 92, 89, 87, 86, 91],
]

THICKNESS_VALUES = [
    # Layer 0 
    [0.10, 0.12, 0.15, 0.18, 0.20, 0.22, 0.25, 0.28, 0.30, 0.32, 0.35],
    # Layer 1 
    [0.05, 0.07, 0.10, 0.12, 0.15, 0.18, 0.20, 0.22, 0.25, 0.28, 0.30],
    # Layer 2 
    [0.08, 0.10, 0.12, 0.14, 0.16, 0.18, 0.20, 0.22, 0.24, 0.26, 0.28],
]

TOTAL_THICKNESS_TARGET = 0.70   # µm
THICKNESS_PENALTY_W = 0.0       # set >0 to penalize deviation from target

# ====== DERIVED ======
# Allow different number of options per layer
OPTIONS_PER_LAYER = [len(opts) for opts in ABS_VALUES]
assert len(ABS_VALUES) == NUM_LAYERS == len(THICKNESS_VALUES)
for i in range(NUM_LAYERS):
    assert len(ABS_VALUES[i]) == len(THICKNESS_VALUES[i]), f"Layer {i}: lengths mismatch."

# ====== MERIT (lower is better for sorting) ======
# We want to MAXIMIZE mean absorption, so return negative of it (+ optional penalty)
def merit(design):
    absorptions = [ABS_VALUES[i][design[i]] for i in range(NUM_LAYERS)]
    thicknesses = [THICKNESS_VALUES[i][design[i]] for i in range(NUM_LAYERS)]
    mean_abs = sum(absorptions) / NUM_LAYERS
    total_thk = sum(thicknesses)
    penalty = THICKNESS_PENALTY_W * abs(total_thk - TOTAL_THICKNESS_TARGET)
    return -(mean_abs) + penalty

# ====== GA PIECES (unchanged structure) ======
def random_design():
    # pick a valid option index for each layer
    return [random.randrange(OPTIONS_PER_LAYER[i]) for i in range(NUM_LAYERS)]

def initialize_population():
    return [random_design() for _ in range(POP_SIZE)]

def crossover(p1, p2):
    point = random.randint(1, NUM_LAYERS - 1)
    return p1[:point] + p2[point:], p2[:point] + p1[point:]

def mutate(design):
    if random.random() < MUTATION_RATE:
        i = random.randrange(NUM_LAYERS)
        design[i] = random.randrange(OPTIONS_PER_LAYER[i])
    return design

def select(pop):
    return sorted(pop, key=merit)[:POP_SIZE]

def refine(design):
    # no-op for discrete choices (kept to match your original flow)
    return design

def describe(design):
    absorptions = [ABS_VALUES[i][design[i]] for i in range(NUM_LAYERS)]
    thicknesses = [THICKNESS_VALUES[i][design[i]] for i in range(NUM_LAYERS)]
    return {
        "indices": design,
        "layer_absorptions_%": absorptions,
        "layer_thicknesses_um": thicknesses,
        "mean_absorption_%": sum(absorptions) / NUM_LAYERS,
        "total_thickness_um": sum(thicknesses),
        "merit": merit(design),
    }

def memetic_algorithm():
    population = initialize_population()
    for g in range(GENERATIONS):
        children = []
        for i in range(0, POP_SIZE, 2):
            c1, c2 = crossover(population[i], population[(i + 1) % POP_SIZE])
            children += [mutate(c1), mutate(c2)]
        population += children
        population = select(population)
        population[0] = refine(population[0])

        best = describe(population[0])
        print(f"\nGeneration {g+1}")
        print(" Best indices:", best["indices"])
        print(f" Mean absorption: {best['mean_absorption_%']:.2f}%"
              f" | Total thickness: {best['total_thickness_um']:.3f} µm")
    return population

# ====== RUN ======
final_pop = memetic_algorithm()
# Report Top-3 from final population
ranked = sorted(final_pop, key=merit)
for rank, d in enumerate(ranked[:3], 1):
    desc = describe(d)
    print(f"#{rank} indices: {desc['indices']}, "
          f"mean_abs={desc['mean_absorption_%']:.2f}%, "
          f"total_thk={desc['total_thickness_um']:.3f} µm")
