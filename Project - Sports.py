import random as r

def t_code(N):
    if N=='KAD':
        tcd=str(len(Kabaddi)+1)
        return 'KAD-'+tcd
    elif N=='CRI':
        tcd=str(len(Cricket)+1)
        return 'CRI-'+tcd
    else:
        tcd=str(len(Football)+1)
        return 'FBL-'+tcd
    
def reg(N):
    print("Please fill the details give below correctly and carefully")
    tname=input("Enter Team name :")
    print("\nCoach Information :")
    cname=input("Enter Coach name :")
    cage=int(input("Enter Coach age :"))
    cno=int(input("Enter Coach mobile number in 10 digit format :"))
    C_info=[cname,cage,cno]
    if N=='KAD':
        print("\nPlayers Information (11 players) :")
        P_info=[]
        for i in range(11):
            print(i+1,end='.')
            pname=input("\nEnter player name :")
            page=int(input("Enter player age :"))
            pgno=int(input("Enter player jersey number :"))
            P_info.append([pname,page,pgno])
    else:
        print("\nPlayers Information (15 players) :")
        P_info=[]
        for i in range(15):
            print(i+1,end='.')
            pname=input("\nEnter player name :")
            page=int(input("Enter player age :"))
            pgno=int(input("Enter player jersey number :"))
            P_info.append([pname,page,pgno])
    team={"T_name":tname,"C_info":C_info,"P_info":P_info}
    T_code=t_code(N)
    Sports[N][T_code]=team
    print("You registration is successfully approved.")
    print("Your important details :")
    print("1. Sports Code :",N)
    print("2. Team Code :",T_code)
    print("NOTE : Please make sure to remember these details well")
             
def t_info(N):
    for i in Sports:
        if N==i:
            a=1
            print("Team no. ","   Team Name")
            for j in Sports[i]:
                print(a,'                       ',Sports[i][j]['T_name'])
                a+=1
            tcd=input("Enter your Team Code correctly :")
            f=False
            for j in Sports[i]:
                if j==tcd:
                    f=True
                    print("Your Team Information :")
                    print("Team Name :",Sports[i][j]['T_name'])
                    print("Coach Information :",'\nName :',Sports[i][j]['C_info'][0],'\nAge :',Sports[i][j]['C_info'][1],'\nMobile number :',Sports[i][j]['C_info'][2])
                    print("Playes Information :")
                    print("Name "," Age "," Jersey no.")
                    for k in Sports[i][j]['P_info']:
                        print(k[0],k[1],k[2])
            if f:
                 pass
            else:
                 print("No team found")
       
def schd(N):
    teams=Sports[N]
    if len(teams)%2==0:
        a=1
        for i in teams:
            if a==len(teams)-1:
                team=teams[i]['T_name']
            a+=1
        print("Your next match is with :",team)
    else:
        print("Your team is bye to next round")
    
def play(N):
    global eteams
    teams=[]
    for i in Sports[N]:
        teams.append(Sports[N][i]['T_name'])
    teams=list(set(teams)-set(eteams))
    l=len(teams)
    if l%2!=0:
        a=1
        for i in range(0,l-1,2):
            print("Match -",a)
            print(teams[i]," v/s ",teams[i+1])
            a+=1
            if N=='KAD':
                r1=r.randint(15,40)
                r2=r.randint(15,40)
                F='Points '
            elif N=='CRI':
                r1=r.randint(0,100)
                r2=r.randint(0,100)
                F='Runs '
            else:
                r1=r.randint(0,10)
                r2=r.randint(0,10)
                F='Goals '
            if r1>r2:
                print("Team ",teams[i]," won the match and team ",teams[i+1]," has been eliminated")
                print(F+"SCORE :")
                print(teams[i]+' scores :',r1)
                print(teams[i+1]+' scores :',r2)
                eteams.append(teams[i+1])
            elif r1<r2:
                print("Team ",teams[i+1]," won the match and team ",teams[i]," has been eliminated")
                print(F+"SCORE :")
                print(teams[i]+' scores :',r1)
                print(teams[i+1]+' scores :',r2)
                eteams.append(teams[i])
            else:
                print("The match beween team ",teams[i]," and team ",teams[i+1]," has been tied")
                print(F+"SCORE :")
                print(teams[i]+' scores :',r1)
                print(teams[i+1]+' scores :',r2)
        if l>3:
            print("Your team is bye to next round")
        elif l==3:
            print("Your team is qualified for Finals")
    else:
        if l>2:
            a=1
            for i in range(0,l-1,2):
                print("Match -",a)
                print(teams[i]," v/s ",teams[i+1])
                a+=1
                if N=='KAD':
                    r1=r.randint(15,40)
                    r2=r.randint(15,40)
                    F='Points '
                elif N=='CRI':
                    r1=r.randint(0,100)
                    r2=r.randint(0,100)
                    F='Runs '
                else:
                    r1=r.randint(0,10)
                    r2=r.randint(0,10)
                    F='Goals '
                if r1>r2:
                    print("Team ",teams[i]," won the match and team ",teams[i+1]," has been eliminated")
                    print(F+"SCORE :")
                    print(teams[i]+' scores :',r1)
                    print(teams[i+1]+' scores :',r2)
                    eteams.append(teams[i+1])
                elif r1<r2:
                    print("Team ",teams[i+1]," won the match and team ",teams[i]," has been eliminated")
                    print(F+"SCORE :")
                    print(teams[i]+' scores :',r1)
                    print(teams[i+1]+' scores :',r2)
                    eteams.append(teams[i])
                else:
                    print("The match beween team ",teams[i]," and team ",teams[i+1]," has been tied")
                    print(F+"SCORE :")
                    print(teams[i]+' scores :',r1)
                    print(teams[i+1]+' scores :',r2)
            print("Match -",a)
            print(teams[-2]," v/s ",teams[-1])
            print("TOSS :")
            toss=input("Heads(0) or Tails(1) :")
            etoss=r.randint(0,1)
            if toss==etoss:
                print("You won the toss")
                if N=='KAD':
                    input("Choose to? (Raid/Court) :")
                elif N=='CRI':
                    input("Choose to? (Bat/Ball) :")
                else:
                    input("Choose to? (Kick/Receive) :")
                R=r.randint(0,100)
                print("Team ",teams[-1]," won the match and team ",teams[-2]," has been eliminated")
                print(F+"SCORE :")
                print(teams[-1]+' scores :',R+41)
                print(teams[-2]+' scores :',R)
                eteams.append(teams[-2])
                print("Congratulations, your team has been qualified for next round")
            else:
                print("You loss the toss")
                R=r.randint(0,100)
                print("Team ",teams[-2]," won the match and team ",teams[-1]," has been eliminated")
                print(F+"SCORE :")
                print(teams[-2]+' scores :',R+41)
                print(teams[-1]+' scores :',R)
                eteams.append(teams[-1])
                print("Your team has been eliminated from tournament, better luck next time")
        elif l==2:
            print("This is the Final Match of the 'Maha Tournament 2025' !!!")
            print(teams[-2]," v/s ",teams[-1])
            print("TOSS :")
            toss=input("Heads(0) or Tails(1) :")
            etoss=r.randint(0,1)
            if toss==etoss:
                print("You won the toss")
                if N=='KAD':
                    input("Choose to? (Raid/Court) :")
                elif N=='CRI':
                    input("Choose to? (Bat/Ball) :")
                else:
                    input("Choose to? (Kick/Receive) :")
            else:
                print("You loss the toss")
            if N=='KAD':
                    r1=r.randint(15,40)
                    r2=r.randint(15,40)
                    F='Points '
            elif N=='CRI':
                    r1=r.randint(0,100)
                    r2=r.randint(0,100)
                    F='Runs '
            else:
                    r1=r.randint(0,10)
                    r2=r.randint(0,10)
                    F='Goals '
            if r1>r2:
                    print("Team ",teams[-1]," won the final match and team ",teams[-2]," has been eliminated")
                    print(F+"SCORE :")
                    print(teams[-1]+' scores :',r1)
                    print(teams[-2]+' scores :',r2)
                    print("Congratulations, Your team has won the'Maha Tournament 2025'!!!")
            elif r1<r2:
                    print("Team ",teams[-2]," won the final match and team ",teams[-1]," has been eliminated")
                    print(F+"SCORE :")
                    print(teams[-1]+' scores :',r1)
                    print(teams[-2]+' scores :',r2)
                    print("Soo Close! but your team has lost the final, better luck next time")
            else:
                    print("Team ",teams[-1]," won the final match and team ",teams[-2]," has been eliminated")
                    print(F+"SCORE :")
                    print(teams[-1]+' scores :',r1+1)
                    print(teams[-2]+' scores :',r2)
                    print("Congratulations, Your team has won the'Maha Tournament 2025'!!!")
               
def updt(N):
    tcd=input("Enter your Team Code correctly :")
    f=False
    for i in Sports[N]:
        if i==tcd:
            f=True
            print("What do you want to update :")
            print("1. Team Name\n2. Coach Information\n3. Player Information")
            ch=int(input("Enter according to series (1,2,3) here :"))
            if ch==1:
                ntn=input("Enter new name for your team :")
                Sports[N][i]['T_name']=ntn
            elif ch==2:
                ncn=input("Enter new name for coach :")
                nca=int(input("Enter new age of coach :"))
                ncm=int(input("Enter new mobile number of coach :"))
                Sports[N][i]['C_info'][0]=ncn
                Sports[N][i]['C_info'][1]=nca
                Sports[N][i]['C_info'][2]=ncm
            elif ch==3:
                for j in Sports[N][i]['P_info']:
                    print("Name :",j[0])
                    print("Age :",j[1])
                    print("Jersey number :",j[2])
                    yn=input("You want to update this record? (yes/no) :")
                    if yn.lower()=='yes':
                        npn=input("Enter new name :")
                        npa=int(input("Enter new age :"))
                        npj=int(input("Enter new jersey number :"))
                        j[0]=npn
                        j[1]=npa
                        j[2]=npj
            else:
                print("Inappropriate value entered, try again")
    if f:
        print("Data updated successfully")
    else:
        print("No team found")
    
    

#_Data_
Kabaddi={'KAD-1':{'T_name':'DHJ','C_info':['Maheshbhai',45,9195790],'P_info':[['A',19,1],['B',19,2],['C',19,3],['D',19,4],['E',19,5],['F',19,6],['G',19,7],['H',19,8],['I',19,9],['J',19,10],['K',19,11]]},'KAD-2':{'T_name':'HTE','C_info':['Maheshbhai',45,9195790],'P_info':[['A',19,1],['B',19,2],['C',19,3],['D',19,4],['E',19,5],['F',19,6],['G',19,7],['H',19,8],['I',19,9],['J',19,10],['K',19,11]]},'KAD-3':{'T_name':'WNS','C_info':['Maheshbhai',45,9195790],'P_info':[['A',19,1],['B',19,2],['C',19,3],['D',19,4],['E',19,5],['F',19,6],['G',19,7],['H',19,8],['I',19,9],['J',19,10],['K',19,11]]}}
Cricket={'CRI-1':{'T_name':'SAP','C_info':['Munnabhai',43,9184790],'P_info':[['A',19,1],['B',19,2],['C',19,3],['D',19,4],['E',19,5],['F',19,6],['G',19,7],['H',19,8],['I',19,9],['J',19,10],['K',19,11],['L',19,12],['M',19,13],['N',19,14],['O',19,15]]},'CRI-2':{'T_name':'ZAB','C_info':['Munnabhai',43,9184790],'P_info':[['A',19,1],['B',19,2],['C',19,3],['D',19,4],['E',19,5],['F',19,6],['G',19,7],['H',19,8],['I',19,9],['J',19,10],['K',19,11],['L',19,12],['M',19,13],['N',19,14],['O',19,15]]},'CRI-3':{'T_name':'AKR','C_info':['Munnabhai',43,9184790],'P_info':[['A',19,1],['B',19,2],['C',19,3],['D',19,4],['E',19,5],['F',19,6],['G',19,7],['H',19,8],['I',19,9],['J',19,10],['K',19,11],['L',19,12],['M',19,13],['N',19,14],['O',19,15]]}}
Football={'FBL-1':{'T_name':'OCQ','C_info':['Majnubhai',42,9184790],'P_info':[['A',19,1],['B',19,2],['C',19,3],['D',19,4],['E',19,5],['F',19,6],['G',19,7],['H',19,8],['I',19,9],['J',19,10],['K',19,11],['L',19,12],['M',19,13],['N',19,14],['O',19,15]]},'FBL-2':{'T_name':'TIC','C_info':['Majnubhai',42,9184790],'P_info':[['A',19,1],['B',19,2],['C',19,3],['D',19,4],['E',19,5],['F',19,6],['G',19,7],['H',19,8],['I',19,9],['J',19,10],['K',19,11],['L',19,12],['M',19,13],['N',19,14],['O',19,15]]},'FBL-3':{'T_name':'HUS','C_info':['Majnubhai',42,9184790],'P_info':[['A',19,1],['B',19,2],['C',19,3],['D',19,4],['E',19,5],['F',19,6],['G',19,7],['H',19,8],['I',19,9],['J',19,10],['K',19,11],['L',19,12],['M',19,13],['N',19,14],['O',19,15]]}}
Sports={'KAD':Kabaddi,'CRI':Cricket,'FBL':Football}



#_Main_
print("#===-------Maha Tournament Competition 2025-------===#")
global eteams
eteams=[]
while 1:
    print("---------------------------------------------------------------------------------------------------------------")
    print("Choose your respective sport from the following :")
    print("1. Kabaddi\n2. Cricket\n3. Football")
    ch=int(input("Enter according to series (1,2,3) here :"))
    if ch==1:
        N='KAD'
        while 1:
            print("What you are searching from the following :")
            print("1. Registration\n2. Team Information\n3. Schedule for next match\n4. Update Team Information\n5. Play Match\n6. Exit")
            ch=int(input("Enter according to series (1,2,3,4,5,6) here :"))
            if ch==1:
                reg(N)
            elif ch==2:
                t_info(N)
            elif ch==3:
                schd(N)
            elif ch==4:
                updt(N)
            elif ch==5:
                play(N)
            elif ch==6:
                print("Thank you for your cooperation")
                break
            else:
                print("Your entered choice is invalid, please try again.")
        break
    elif ch==2:
        N='CRI'
        while 1:
            print("What you are searching from the following :")
            print("1. Registration\n2. Team Information\n3. Schedule for next match\n4. Update Team Information\n5. Play Match\n6. Exit")
            ch=int(input("Enter according to series (1,2,3,4,5,6) here :"))
            if ch==1:
                reg(N)
            elif ch==2:
                t_info(N)
            elif ch==3:
                schd(N)
            elif ch==4:
                updt(N)
            elif ch==5:
                play(N)
            elif ch==6:
                print("Thank you for your cooperation")
                break
            else:
                print("Your entered choice is invalid, please try again.")
        break
    elif ch==3:
        N='FBL'
        while 1:
            print("What you are searching from the following :")
            print("1. Registration\n2. Team Information\n3. Schedule for next match\n4. Update Team Information\n5. Play Match\n6. Exit")
            ch=int(input("Enter according to series (1,2,3,4,5,6) here :"))
            if ch==1:
                reg(N)
            elif ch==2:
                t_info(N)
            elif ch==3:
                schd(N)
            elif ch==4:
                updt(N)
            elif ch==5:
                play(N)
            elif ch==6:
                print("Thank you for your cooperation")
                break
            else:
                print("Your entered choice is invalid, please try again.")
        break
    else:
        print("Invalid value entered, please try again correctly")
            
            
        
    
