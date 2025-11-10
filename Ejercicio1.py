autos = [
    {'role' : 'mage', 'region' : 'ixtal', 'name' : 'Neeko' },
    {'role' : 'tank', 'region' : 'zaun', 'name' : 'Rammus' },
    {'role' : 'fighter', 'region' : 'noxus', 'name' : 'Darius' },
    {'role' : 'mage', 'region' : 'ionia', 'name' : 'Ahri' }
]

# Ordenar por 'role, region o name'
ordenados = sorted(autos, key=lambda x: x['role'])
print(ordenados)