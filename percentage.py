print("Enter marks obtained in 4 subjects")
math = int(input("maths :"))
english = int(input("english :"))
science = int(input("science :"))
hindi = int(input("hindi :"))

sum = math+science+english+hindi
print("sum of maths,science,english and hindi =",sum)
perc = (sum/400)*100
print(end="percentage mark = ")
print(perc)
