import os
Animes = ["Dragon_ball_Z", "One_peice","Attack_On_titan","vinland_Saga"] 
file_path = "file_handling//List.html"
with open (file_path, "a") as file:
    for Anime in Animes :
        file.write(Anime + "\n")
    print("The file has been updated !")    


