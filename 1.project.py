# Quiz Programe 
print('Hello welcome to the quiz')
while True:
    print('''1. Pokemon Quiz
      2. Anime Quiz
      3. Marvel Quiz''')
    a=int(input('Which Quiz do you want to play ?'))
    if a==1:
        print ('Welcome to the pokemon quiz: ')
        print('''Ready or not here comes the first question:''')
        a1=input('''1. Which pokemon has the highest base stats?
          A. Mewtwo
          B. Arceus
          C. Rayquaza
          D. Eternatus \n''')
        a2=input('''2. Which pokemon's desgine was first created by the pokemon company?
          A. Pikachu
          B. Bulbasaur
          C. Rydon
          D. Mew\n''')
        a3=input('''3. Who is the creater of pokemon?
          A. Satoshi Tajiri
          B. Oda Eiichiro
          C. Masashi Kishimoto
          D. Akira Toriyama\n''')
        a4=input('''4. Which pokemon was planed to be the mascot of pokemon?
             A. Pikachu
             B. Clefairy
             C. Jigglypuff
             D. Charmender\n''')
        a5=input('''5. Which is the highest grossing pokemon movie after "Pokemon The Movie Detective Pikachu"?
             A. Pokemon The Movie: I Choose You!
             B. Pokemon The Movie: The Power of Us
             C. Pokemon The Movie: Mewtwo Strikes Back (1998)
             D. Pokemon The Movie: Genesect and the Legend Awakened\n''')

        s1=0
        if a1=='B' or a1=='b':
            s1+=1
        if a2=='C' or a2=='c':
            s1+=1
        if a3=='A' or a3=='a':
            s1+=1
        if a4=='B' or a4=='b':
            s1+=1
        if a5=='C' or a5=='c':
            s1+=1
        print('Your score is: ',s1)
        print('Thank you for playing the pokemon quiz')
    k=input('Do you want to play another quiz? (Y/N)')
    if k=='N' or k=='n':
        break