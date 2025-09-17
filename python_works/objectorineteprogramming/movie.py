class Movie:

    def __init__(self,title,director,language,year):

        self.title = title

        self.director = director

        self.language = language

        self.year = year

    def display_movie(self):

        print(self.title,self.director ,self.language,self.year)

    def __str__(self):
        
        return self.language

Movie_insatnce1 = Movie("manichithratahzhu","hanna","malayalam",2012)

Movie_insatnce1.display_movie()
    
print(Movie_insatnce1)