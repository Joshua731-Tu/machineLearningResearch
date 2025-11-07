# # multiple dictionaries in species list
# # given list, iterate through the list and get the name for each name in the dictionary

# def most_endangered(species_list):
#     population = species_list[0]
#     #species_name = species_list[0]

#     for animal in species_list:
#         if animal["population"] < population["population"]:
#             population = animal
#     return population
        
    
# species_list = [
#     {"name": "Amur Leopard",
#      "habitat": "Temperate forests",
#      "population": 84
#     },
#     {"name": "Javan Rhino",
#      "habitat": "Tropical forests",
#      "population": 72
#     },
#     {"name": "Vaquita",
#      "habitat": "Marine",
#      "population": 10
#     }
# ]

# print(most_endangered(species_list))

def count_endangered_species(endangered_species, observed_species):
    count=0
    end_set = set(endangered_species)
    for letter in observed_species:
        if letter in end_set:
            count += 1
    return count

endangered_species1 = "aA"
observed_species1 = "aAAbbbb"

endangered_species2 = "z"
observed_species2 = "ZZ"

print(count_endangered_species(endangered_species1, observed_species1)) 
print(count_endangered_species(endangered_species2, observed_species2))  
       