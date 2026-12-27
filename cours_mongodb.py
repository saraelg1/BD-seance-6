from pymongo import MongoClient

client=MongoClient('mongodb://localhost:27017/')

db=client['boutique']
for produit in db.produits.find(
  {'stock': {'$gt': 0}},
  {'_id': 1, 'nom': 0}
):
    print(produit['_id'])
