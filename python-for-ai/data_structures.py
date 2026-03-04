'''
List: Like a shopping list
Dictionary : key value pairs
Tuples:Like a coordinates (fixed values)
Sets : Like a bag of unique items
'''

#Lists*****************************************************
age=21
has_liscense =True
my_lists= ["swaraj",21,age,True,has_liscense]


name =my_lists[0]
age=my_lists[1]
has_liscense =my_lists[-1]
persona_info = my_lists[0:2]  #range in list

my_lists[0:]

my_lists[0]="jagtap"  #override list

my_lists.append("swaraj")
my_lists.remove("swaraj")
my_lists.insert(0,"swaraj")

num= [1,3,4,5,4,1]
print(len(num))
print(num.count(4))
num.sort()
print(num)
num.reverse()
print(num)

new_list=num.copy()



#Dictionaries *****************************************************
person={
    "name":"swaraj",
    "age":21,
    "city":"pune"
}

person["name"]
person["name"]="jagtap"
person["license"]=True

del person["license"]

print(person.keys())
print(person.values())
print(person.items())

if "name" in person:
    print("name found")

#update multiple values in deictionaries
person.update({"name":"Jagtap","city":"Mumbai"})



#Tuples*********************************************************

empty=()

point =(3,5)
colors=("red","blue","green")

colors[0]  

#*****************************************************************


#Sets /no duplicate **********************************************
#sets can be created in two ways 1. set() and {}

empty_set =set()
numbers ={1,2,3,5,6}
fruits =set(["banana","apple","orrange"])

#From list (remove duplicates)
score =[85,52,90,45,90]
unique_score =set(score)




