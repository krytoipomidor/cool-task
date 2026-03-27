#n = int(input("Введіть число:"))
#numbers = []
#or i in range (1, n +1):
    #numbers.append(i)
#print(numbers)


#n = int(input("Введіть число:"))
#kaka = list(range(1, n + 1))
#nova = []
#for num in kaka:
    #nova.append(num ** 4)
#print(nova)


#n = int(input("Введіть натуральне число:"))
#raws = []
#for i in range(n):
    #raw = []
    #for j in range(1, n + 1):
        #raw.append(i * n + j)
    #raws.append(raw)
#print(raws)



#numbers = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71]
#print("15 елемент списку", numbers[14])
#print("Останній елемент:", numbers[-1])
#da_last = [numbers[i] for i in range(len(numbers)) if i % 2 == 1]
#print("Елементи з непарним індексом:", da_last)
#print("Перші 8 елементів:", numbers[:8])
#print("Сума min + max:", min(numbers) + max(numbers))
#average = sum(numbers) / len(numbers)
#print("Середнє арифметичне:", average)
#product = 1
#for i in range(5):
    #product *= numbers[i]
#print("Добуток перших 5:", product)



#letters = 'abcdefghijklmnopqrstuvwxyz'
#result = [letters[i] * (i + 1) for i in range(26)]
#print(result)



#l = [130, 20, 80]
#l.insert(1, [1, 2])
#l.extend([1, 2, 80, 4, -5, 20, 30])
#print(l)



#fruits = ['apple', 'banana', 'cherry']

#fruits1 = fruits.copy()
#fruits1.append('kiwi')
#print("Після append():", fruits1)

#fruits2 = fruits.copy()
#fruits2.extend('kiwi')
#print("Після extend('kiwi'):", fruits2)


#fruits3 = fruits + ['kiwi']
#print("Після + ['kiwi']:", fruits3)