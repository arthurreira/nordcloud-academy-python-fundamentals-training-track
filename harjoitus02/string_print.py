

nimi = "Marianna pergules"

###[start : end : step]   
print ("Valittu nimi:", nimi)
print("Tulosta merkkijonon pituus ruudulle:", len(nimi))

print("Tulosta merkkijono kokonaan isoin kirjaimin (all caps):", nimi.upper())

print("Tulosta merkkijono kolmannesta merkistä eteenpäin:", nimi[2:])

print("Tulosta merkkijono viidenteen merkkiin saakka:", nimi[:5])

print("Tulosta merkkijonon joka toinen kirjain:", nimi[::2])

if nimi == nimi[::-1]:
    print("Merkkijono on palindromi.")
else:
    print("Merkkijono ei ole palindromi.")
