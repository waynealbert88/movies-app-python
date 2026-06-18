from datamovies import display_user_interface,Select_available_package,add_movies,display_movie,update_movie,search_movie,delete_movie
def show_menu():
    print("======== Wayneflix App=======")
    print("1. Add a movie")
    print("2. Display a movie")
    print("3. Search a movie")
    print("4. Delete a movie")
    print("5. Update a movie")
    print("6. Select a package")
    print("7. Show user interface")
    print("8. Quit")

def main():
    while True:
        show_menu()    
        choice=input("Enter your choice (1-8):")
        if choice == "1":
            title=input("Enter title of the new movie:")
            producer=input("Enter author of the new movie:")
            
            add_movies(title,producer)
        elif choice =="2":
            display_movie()
        elif choice == "3":
            title=input('Enter the title of the movie you wish to search:')
            search_movie(title)
        elif choice == "4":
            title=input('Enter the title of the movie you wish to delete:')
            delete_movie(title)
        elif choice == "5":
            title=input('Enter the title of the movie you wish to update:')
            update_movie(title)
        elif choice == "6":
            package=input("Enter the subscription package of your choice:")
            Select_available_package()
        elif choice == "7":
            display_user_interface()

        elif choice == "8":
            print("👋👋👋 Goodbye")    
            break  
main()  