from faker import Faker #generate fake candidate names
import random #generates random values and selections
import matplotlib.pyplot as plt # imports the pyplot module from the matplotlib library so we can create graphs and visualize data

fake =Faker() #creates an object called fake using the Faker class
candidates = {} #creates an empty Dictionary called candidates
grades = {} #store each candidate's grades in the eight subjects
programs = {} #store the engineering schools and their available seats
ranks = {} #store two things for each candidate: 1- Their Global Score 2- Their Rank
choices = {} #store the three preferred university programs chosen for each candidate
results = {} #store the final university assignment of each candidate
grades_list = [] #Creates an empty List called grades_list
n=1000 #no. of condidates

# a functions that creates condidates lists
def create_candidates_list() :
    candidates.clear() #this empties the candidates dictionary, remove old candidate data before generating a new list
    with open("Candidates.txt", "w") as f: #opens a file called Candidates.txt so the program can write information into it.
        for i in range(n) : #we want to generate 1,000 candidates, one at a time
            #generates a random 8-digit CIN for a candidate
            cin=str(random.randrange(0, 2))+str(random.randrange(1000000, 9999999))
            while cin in candidates: #Is this CIN already used by another candidate
                cin = str(random.randrange(0, 2)) + str(random.randrange(1000000, 9999999))
            last=str(fake.last_name()) #generates a random last name for the candidate
            first=str(fake.first_name()) #generates a random first name for the candidate
            track=random.choice(['MP','PC'])  #randomly assigns an academic track to the candidate: MP or PC.
            candidates.update({cin:[last,first,track]}) #adds the candidate's information to the candidates dictionary
            f.write(cin+' '+last+' '+first+' '+track+'\n')  #writes the candidate's information into the Candidates.txt file
# generate random grades for all the candidates and save them in Grades.txt
def create_grades() :
    if not candidates: #checks whether the candidates dictionary is empty
        print('run 1 first') #it reminds the user to execute function 1 (create_candidates_list) before generating grades
        return
    grades.clear() #empties the grades dictionary before generating new grades
    with open("Grades.txt", 'w' ) as f: #open a file called Grades.txt so the program writes the grades there
        for cin in candidates:
            #for each cin, generate a random  grade between 0 and 20 for each subject
            anal=random.randrange(0, 21)
            alg=random.randrange(0, 21)
            phy=random.randrange(0, 21)
            chem=random.randrange(0, 21)
            Cs=random.randrange(0, 21)
            STA=random.randrange(0, 21)
            fr=random.randrange(0, 21)
            eng=random.randrange(0, 21)
            grades.update({cin:[anal,alg,phy,chem,Cs,STA,fr,eng]}) #adds the candidate's CIN as the key and their 8 grades as a list (value) in the grades dictionary.
            f.write(str(cin)+' '+str(anal)+' '+str(alg)+' '+str(phy)+' '+str(chem)+' '+str(Cs)+' '+str(STA)+' '+str(fr)+' '+str(eng)+'\n')
#create the available university programs and their admission capacities
def create_programs():
    programs.clear()
    unis = ["HIDE", "ENIT", "INSAT", "ENSI", "SUPCOM", "ENSIT"]
    c=random.sample(range(1, 10), len(unis)) #generates 6 unique random numbers between 1 and 9 and stores them in the list c
    for i in range (len(unis)): #iterate from 0 to 5
        code = "P0" + str(c[i]) # for each i, we will add before it "P0". to form a code.
        programs.update({code:[unis[i],random.randint(1,4)]}) # saves in dictionary as the code: uvi and seat number

def create_rank():
    if not grades :
        print("run 2 first") # if the grade dictionary is empty display a warning
        return
    ranks.clear()
    for d in candidates.keys() : #loop through all condidates CINs
        #multiplies every grade by its coefficient, then adds all the results together
        GS=(grades[d][0]*8) + (grades[d][1]*6) + (grades[d][2]*8) + (grades[d][3]*6) + (grades[d][4]*6) + (grades[d][5]*4) + (grades[d][6]*3) + (grades[d][7]*3)
        ranks.update({d:[GS,0]}) #adds the candidate's score to the ranks dictionary (0 is the temp value for rank)

    for i in ranks: #Loops through every key (CIN) in the ranks dictionary, one candidate at a time
        curr=ranks[i][0] #Retrieves the global score of the current candidate and stores it in a variable called curr
        num_rank=1 # assuming current candidate is in the first place
        for j in ranks:
            if ranks[j][0]>curr: #checks whether candidate j has a higher global score than the current candidate i
                num_rank=num_rank+1 #Increases the current candidate's rank number by 1 every time the program finds someone with a higher score.
        ranks[i][1]=num_rank #replaces the 0, with the new rank we found
    sorted_ranks=sorted(ranks, key=lambda cin: ranks[cin][1])# Sort the candidates' CINs according to their rank, starting with rank 1.
    #kambda is an anonymous function. it takes a candidate's CIN and returns their rank so that sorted() can sort candidates according to their ranks.
    #didnt understand the lamba part found it on www.geeksforgeeks.org
    with open("Rank.txt", 'w') as f: #open the rank.txt
        for cin in sorted_ranks: #Loops through the candidate CINs in sorted_ranks, which are already ordered from rank 1 to the last rank
            f.write(str(cin) + " " + str(ranks[cin][0]) + " " + str(ranks[cin][1]) + "\n") # cin + Gs + rank

def create_choices():
    if not candidates: #check that dict is not empty
        print("run 1 first")
        return
    if not programs: #check that dict is not empty
        print("run 3 first")
        return
    choices.clear() #
    #This part gives each candidate 3 randomly selected university preferences
    for d in candidates: # d id the candidate CIN
        ouu=programs.keys() #gets all the keys from the programs dictionary. the keys are the program codes P0_
        c=random.sample(list(ouu),3) #randomly selects 3 different elements from that list of ouu
        choices.update({d:c}) #adds the candidate's CIN as a key and their 3 selected preferences as the value
# a function to create results
def create_results():
    # check if ranks and choices dictionary are empty
    if not ranks :
        print("run 4 first")
        return
    if not choices:
        print("run 5 first")
        return
    results.clear() #clear dictionary
    with open("Results.txt", 'w') as f: # we will write in the result.txt
        sorted_ranks = sorted(ranks, key=lambda cin: ranks[cin][1]) #sorts the candidate CINs
        #lambda cin, creates a small function that receives a candidate's CIN.

        #checks each candidate's university preferences and assigns them a place if seats are available
        for d in sorted_ranks: #loops through candidates starting with the highest-ranked candidate
            for j in choices[d]: #loops through the three university preferences of that candidate, in their preference order
                if programs[j][1]>0: #checks whether the university represented by j still has available seats
                    programs[j][1] =programs[j][1]-1 #if a seat is available, subtracts one from its capacity.
                    results.update({d:j}) #adds the candidate's CIN as a key and their assigned university program as the value
                    f.write(f"{d} {j}\n") #write that in the file
                    break #because the candidate has already received a university place. There is no reason to check their second and third preferences anymore.

def display_statistics():
    if not grades:
        print("run 2 first")
        return
    grades20=list(range(0,21)) #generates numbers from 0 to 20 and put them in a list
    subjects=["Analysis","Algebra","Physics","Chemistry","ComputerScience","STA","French","English"] #Creates a list containing the names of the 8 subjects
    fig , ax=plt.subplots(8,1,sharex=True, sharey=True) # creates 8 graphs arranged vertically, one for each subject
    #counts how many students got each grade and draws the 8 graphs
    for i in range(8): #repeats the process 8 times, once for each subject
        gradesnum = [0] * 21 #Creates a list containing 21 zeros
        for d in grades: #loops through all candidates in the grades dictionary
            gradesnum[grades[d][i]]+=1 #counts how many students received each grade
        ax[i].bar(grades20,gradesnum) #Draws a bar chart for the current subject
        ax[i].set_title(subjects[i]) #Sets the title of the current graph using the corresponding subject name
    plt.show()

def main():
    while True:
        print("*" * 50)
        print("*1- Create the candidates list")
        print("*2- Fill the grades file")
        print("*3- Create the programs dictionary")
        print("*4- Rank the candidates")
        print("*5- Create the choices dictionary")
        print("*6- Create the results file")
        print("*7- Display the statistics")
        print("**0- Quit")
        print("*" * 50)
        c = input("Your choice: ")
        if c == "1":
            create_candidates_list()
        elif c == "2":
            create_grades()
        elif c == "3":
            create_programs()
        elif c == "4":
            create_rank()
        elif c == "5":
            create_choices()
        elif c == "6":
            create_results()
        elif c == "7":
            display_statistics()
        elif c == "0":
            break
        else:
            print("Invalid choice")
main()
create_candidates_list()
create_grades()
create_programs()
create_rank()
create_choices()
create_results()
display_statistics()
