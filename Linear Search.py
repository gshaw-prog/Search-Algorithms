playlist = {"The 01d Bridge", "Down by the Fountain", "Super Searchin'", "Little Red Lies", "Geescht", "Watching Over You"}
foundIndex = -1 
searchTerm = input ("What song are you looking for?")

for name in playlist:
    if (name == searchTerm): 
        foundIndex = name.index 
    
if (foundIndex != -1): 
    print("The song was found at " + str(foundIndex)) 
else:
    print("The song was not found")