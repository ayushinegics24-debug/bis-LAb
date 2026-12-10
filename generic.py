
import random

# 1. Define jobs and their processing times
jobs = {
    "J1": 4,
    "J2": 7,
    "J3": 2,
    "J4": 6,
    "J5": 3,
    "J6": 5
}

num_machines = 3

# 2. Initialize GA parameters
population_size = 10
mutation_rate = 0.1
crossover_rate = 0.8
generations = 50

job_names = list(jobs.keys())
num_jobs = len(job_names)

# 3. Create initial population
# Each gene represents the machine assigned to a job
def create_individual():
    return [random.randint(0, num_machines - 1)
            for _ in range(num_jobs)]

population = [
    create_individual()
    for _ in range(population_size)
]

# 4. Evaluate fitness
def calculate_makespan(individual):
    machine_times = [0] * num_machines

    for i in range(num_jobs):
        machine = individual[i]
        machine_times[machine] += jobs[job_names[i]]

    return max(machine_times)

def fitness(individual):
    return 1 / (1 + calculate_makespan(individual))

# 5. Selection using tournament selection
def selection(population):
    candidates = random.sample(population, 3)
    return max(candidates, key=fitness)

# 6. Crossover
def crossover(parent1, parent2):
    if random.random() < crossover_rate:
        point = random.randint(1, num_jobs - 1)

        child = parent1[:point] + parent2[point:]
        return child

    return parent1[:]

# 7. Mutation
def mutation(individual):
    for i in range(num_jobs):
        if random.random() < mutation_rate:
            individual[i] = random.randint(
                0, num_machines - 1
            )

    return individual

# 8. Iteration
best_solution = None
best_fitness = 0

for generation in range(generations):

    new_population = []

    # Preserve the best individual (elitism)
    current_best = max(population, key=fitness)
    new_population.append(current_best[:])

    while len(new_population) < population_size:

        parent1 = selection(population)
        parent2 = selection(population)

        child = crossover(parent1, parent2)
        child = mutation(child)

        new_population.append(child)

    population = new_population

    # Track the best solution found
    generation_best = max(population, key=fitness)

    if fitness(generation_best) > best_fitness:
        best_fitness = fitness(generation_best)
        best_solution = generation_best[:]

# 9. Output the best solution
print("GENETIC ALGORITHM - JOB SCHEDULING")
print("----------------------------------")

machine_times = [0] * num_machines

for i in range(num_jobs):
    machine = best_solution[i]
    machine_times[machine] += jobs[job_names[i]]

for m in range(num_machines):
    print("\nMachine", m + 1)

    for i in range(num_jobs):
        if best_solution[i] == m:
            print(job_names[i], "-", jobs[job_names[i]], "units")

    print("Total processing time:", machine_times[m])

print("\nBest Makespan:", max(machine_times))

print("\nName: Ayushi Negi, USN: 1BF24CS072")
