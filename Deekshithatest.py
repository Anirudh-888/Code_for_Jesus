# #10/09/2026
# #   str1=" JESUS CHRIST MY FATHER Deekshitha.A Soloman tution centre Drama team "
# # print(str1[1:22])
# # print(str1[23:36])
# # print(str1[-11:-1])
# # print(str1[-34:-12]) 

# # The mistake in your code is
# str1=" JESUS CHRIST MY FATHER Deekshitha.A Soloman tution centre Drama team "
# print(str1[1:22])
# print(str1[23:36])
# print(str1[-11:-1])
# print(str1[-34:-12])
# #11/09/2026
# string="madhu"
# capital=string.upper()
# title=string.title()
# lower=string.lower()
# print(capital)    
# print(string)
# print(title)
# print(lower)
# #17/9/26
# def vowels(name):
#     for i in name:
#         if i=="a" or i=="e" or i=="i" or i=="o" or i=="u":
#             i="*"
#         print(i,end="")    
# vowels("madhu")        

# string="madhu"        
# print(string.upper())
# #18/09/2026
# defparameter(sen):
#     for i in sen:
#         if i=="an" or i=="the" or i=="my":
#             i="_"
#         print(i,end="")    
# parameter("my name is an given name by the ")      
# #18/09/2026 test
# #1 question 
# ch=input("enter your string=")
# for i in range(0,11):
#     print(ch)
# #4 question
# vowels=input("enter your name=")
# for i in vowels:
#     if i=="a" or i=="e" or i=="i" or i=="o" or i=="u":
#         i="*"
#     print(i,end="")  
# #5 question
# hyphen=input("enter your paragraph in one line=")
# for i in hyphen:
#     if i==" ":
#         i="-" 
#     print(i,end="")
with open("tablesbook.txt","w+") as book:
    for j in range(1,21):
        for i in range(1,21):
            content=f"{i}X{j}={i*j}\t"
            book.write(f"{content:<10}")
        book.write("\n")
    book.seek(0)
    readtables=book.read()
    print("The tables in the book",readtables)


