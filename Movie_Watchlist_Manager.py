
all_movies = []

while True:
    print("Press 1 for add movie!")
    print("Press 2 for delete movie!")
    print("Press 3 for view all movies!")
    print("Press 4 for exist!")
    
    choice = input("Enter your Choice: ")

    if choice == '1':
        new_movie = input("Enter your movie title for add: ")
        all_movies.append(new_movie)
        print(f"\n{new_movie} is added successfully\n")
    
    elif choice == '2':
        delete_movie = input("Enter your movie title for delete: ")
        if delete_movie in all_movies:
            all_movies.remove(delete_movie)
            print(f"\n{delete_movie} is deleted successfully\n")
        else:
            print(f"\n{delete_movie} is not in the movie list!\n")
    
    elif choice == '3':
        if all_movies == []:
            print("\nNo movie is available.\n")
        else:
            print("\nAll movies list!")
            cunt = 1
            for movie in all_movies:
                print(f"{cunt}:{movie}")
                cunt+=1
    elif choice == '4':
        print("Thanks for using Movie Watchlist Manager!")
        break
    else:
        print("Invalid Input.Try Agin!")
