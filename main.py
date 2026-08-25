basket1={'apple','banana','orange','jackfruit','mango'}
basket2={'kiwi','grape','tomato','jackfruit'}
basket2.add('plum')
print('basket after adding a fruit',basket2)
union=basket1.union(basket2)
print('all the fruits',union)
common=basket1.intersection(basket2)
print('fruits in both baskets',common)
difference=basket1.difference(basket2)
print('fruits in basket1 only',difference)
print(basket1.symmetric_difference(basket2))