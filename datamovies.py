import os
import json
import getpass
movies=[]
MOVIENAME="movies.json"
# load movies function
def load_movies():
    if os.path.exists(MOVIENAME):
        with open(MOVIENAME,'r') as file:
            return json.load(file)

# save movies function
def save_movies(movie):
    with open(MOVIENAME,'w') as file:
        json.dump(movies,file,indent=4)

# user interface function

def display_user_interface():
    name=input("Please enter your username:")
    password=getpass.getpass("Please input your password:")
    return f" Your username is {name} and the password to your account is{password} "


# package selection function
def Select_available_package():
    available_packages=[
    {"Package": "Gold", "Price":'$190'},
    {"Package": "Silver", "Price":'$150'},
    {"Package": "Bronze", "Price":'$90'}
]
    
    print(f" \nThis are the available packages on offer:")
    for index ,package in enumerate(available_packages,start=1):
        print(f"{index}.Package: {package["Package"]}, Price:{package["Price"]}")
   
    # Get user choise
    choice=input(" Please select a package between (1-3):")

    # input validation to check if a user typed a valid number
    if choice.isdigit():
        choice_idx=int(choice)-1 # convert to a o based index for a python list
        if 0<= choice_idx<len(available_packages):
            selected=available_packages[choice_idx]
            print(f"\n You succesfully selected the {selected["Package"]} package!")
            if selected["Package"] =="Gold":
                print('Welcom VVIP! You get premium access')
            elif selected["Package"] =="Silver":
                print('Welcome VIP! You get standard access')
            elif selected["Package"] =="Bronze":
                print('Welcome user! You get basic  access')
        else:
            print("Invalid input. please enter a number")

# add movies to the list
def add_movies(title,producer):
    movie={
        'id': len(movies)+1,
        'title': title,
        'producer': producer,
        }

    movies.append(movie)
    save_movies(movies) # saves the appended movie into movies.json
    print(f"{title} added succesfully")

# function to display movies
def display_movie():
    if not movies:
        print("No movies available")
        return
    print("All movies")
    for movie in movies:
        print(f'Id: {movie["id"]}')
        print(f'Title: {movie["title"]}')
        print(f'Producer: {movie["producer"]}')

# function to update a movie
def update_movie(title, new_title,new_producer):
    for movie in movies:
        if movie['title'].lower()== title.lower:
            print("Movie found")
            if new_title:
                movie['title']=new_title
            if new_producer :
                movie['producer']=new_producer
            
            
    print(f"Movie {title} not found")
        
def delete_movie(title):
    for movie in movies:
        if movie['title'].lower()== title.lower():
            movies
            movies.remove(movie)
            save_movies(movie)
    print(f"Movie{title} succesfully removed")

def search_movie(title):
    for movie in movies:
        if movie['title'].lower()== title.lower():
            print(f"{movie['title']} by {movie['producer']} is  available😁😁😁")
            return
            print(f"This {title}  movie was not found in the library database")
            



            

        

    