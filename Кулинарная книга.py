def ingridient(string):
    ingridient_name = string[:string.find('|')].strip()
    quantity = string[string.find('|') + 1 :string.rfind('|')].strip()
    measure = string[string.rfind('|') + 1:].strip()
    return {'ingredient_name': ingridient_name, 'quantity': quantity, 'measure': measure}


def get_shop_list_by_dishes(dishes, person_count):
    ingridients = {}
    for dish in dishes:
        for ingridient_info in cook_book[dish]:
            if ingridient_info['ingredient_name'] not in ingridients:
                ingridients[ingridient_info['ingredient_name']] = {'measure' : ingridient_info['measure'],
                                                                'quantity' : int(ingridient_info['quantity']) * person_count}
            else:
                ingridients[ingridient_info['ingredient_name']]['quantity'] += int(ingridient_info['quantity']) * person_count
    return dict(sorted(ingridients.items()))
    


with open("Рецепты.txt", 'r', encoding='utf-8') as f:
    lines = f.readlines()

cook_book = {}
dishes = []
dish = []

for line in lines:
    if len(line.strip()) == 0:
        dishes.append(dish)
        dish = []
    else:
        dish.append(line[:-1])

for dish in dishes:
    cook_book[dish[0]] = []
    for i in dish[2:]:
        cook_book[dish[0]].append(ingridient(i))

print(get_shop_list_by_dishes(['Запеченный картофель', 'Омлет'], 2))