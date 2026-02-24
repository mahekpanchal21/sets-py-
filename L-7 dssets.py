dancing={"mahek","renuka","niya","dhvani","kavya","jiya","vaidehi","diya","disha",'kanika'}
painting={"mahek","renuka","jiya","dhrumi","sweety","kanika","dhruva","heer","kavya","rajvi"}
#joining the groups
print(dancing.union(painting))

#both dancing and painting
print(dancing.intersection(painting))

#likes dancing but don't like painting
print(dancing.difference(painting))

#likes painting but don't like dancing
print(painting.difference(dancing))