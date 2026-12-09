#Определите подпрограмму, которая предлагает пользователю ввести число и сохраняет его в переменной num. Определите другую подпрограмму, которая использует значение num и проводит отсчет от 1 до этого числа.
def enter_number():
    global num
    num = int(input('Please, enter a random number '))

def count():
    for i in range (1, num + 1):
        print (i)

def main():
    enter_number()
    count()

main()