"""
shallow copy =>copy topmlevel objects,share reference of nested loops
deepcopy => copies top level object and nested object
"""

from copy import copy,deepcopy

meghana_fvt_foods =  [
    ["meals","sambar"],
    ["biriyani","lime"],
    ["burger","coffee"]
]

nandana_fvt_foods = deepcopy(meghana_fvt_foods) # deep copy
# nandana_fvt_foods = copy(meghana_fvt_foods) # shallow copy

nandana_fvt_foods[0][0]="dosa"

print(nandana_fvt_foods)
print(meghana_fvt_foods)