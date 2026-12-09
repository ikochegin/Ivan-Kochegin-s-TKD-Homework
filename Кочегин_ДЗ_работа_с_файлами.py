#1. Создайте новый файл с именем Numbers.txt. Добавьте в него пять чисел, которые хранятся в одной строке и разделяются только запятыми. 
#После запуска программы найдите папку, в которой располагается ваша программа; убедитесь в том, что файл был создан. 
#В системе Windows для просмотра содержимого нового текстового файла проще всего воспользоваться «Блокнотом».

file = open("Numbers.txt", "w")
numbers = "6, 7, 14, 67, 214"

file.write(numbers)
file.close()

file = open("Numbers.txt", "r") #проверка содержания файла

contents = file.read()
print("The contents of Numbers.txt:", contents)

file.close()

#2. Создайте и заполните .csv файл, где есть три столбца: Книги, Автор, год выпуска. Назовите его Books.csv.

file = open("Books.csv", "w")

file.write("Books, Author, Year of Publishment\n") 

file.write("Dune, Frank Herbert, 1965\n") #книги взял из предыдущего задания
file.write("Alice's Adventures in Wonderland, Lewis Carroll, 1865\n")
file.write("Jane Eyre, Charlotte Brontë, 1847\n")

file.close()

file = open("Books.csv", "r")
print("The contents of Books.csv:\n")
for row in file:
    print(row)

#3. Используя файл Books.csv из предыдущей программы, предложите пользователю ввести новую запись и добавьте ее в конец файла. 
#Выведите каждую строку файла .csv в отдельной строке.

import csv

book = input("Enter the title of the book: ")
author = input("Enther the author of that book: ")
year = input("Enter the year of publishment: ")

file = open("Books.csv", "a")

new_record = book + ", " + author + ", " + year + "\n"
file.write(new_record)

file.close()

file = open("Books.csv", "r")
for row in file:
    print(row)
file.close()