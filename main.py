from pyscript import document, display
#Code above links the main.py to the index

def general_weighted_average(e):

    #These document.getElementById's avoid repeating results.
    document.getElementById("student_info").innerHTML = " "
    document.getElementById("allGrades").innerHTML = " "
    document.getElementById("finalGWA").innerHTML = " "
    
    """Step 2"""
    #These variables collect the user's input from the text boxes. 
    first_name = document.getElementById('studentFirstName').value
    last_name = document.getElementById('studentLastName').value

    
    #This is the if/if not condition code that ensures that the user fills up all the boxes.
    if not first_name or not last_name:
        document.getElementById("student_info").innerText = "⚠️ ERROR - Please fill out all the boxes!"
        return

    #These variables are the organized data of the user's inputted grades, converted into float data type. 
    # ValueError code is used to make sure that the user fills up all values/boxes for the grade input.
    try:
        Science = float(document.getElementById('grade_Science').value)
        Math = float(document.getElementById('grade_Math').value)
        English = float(document.getElementById('grade_English').value)
        Philosophy = float(document.getElementById('grade_Philosophy').value)
        Filipino = float(document.getElementById('grade_Filipino').value)
        ICT = float(document.getElementById('grade_ICT').value)
        TLE = float(document.getElementById('grade_TLE').value)
        CAT = float(document.getElementById('grade_CAT').value)
        PE = float(document.getElementById('grade_PE').value)
        VE = float(document.getElementById('grade_VE').value)
        Music_Arts = float(document.getElementById('grade_Music and Arts').value)

    except ValueError: 
            display("⚠️ ERROR - Please make sure all the boxes are filled!", target="student_info")
            return 
            #the code return is used to remove the display error once the user clicks the button again after completing all the boxes
    
    subjects = ["Science", "Math", "English", "Philosophy", "Filipino", "ICT", "TLE", "CAT", "PE", "VE", "Music & Arts"]

    """Step 3"""
    #This area contains the subject weights and the computation for the GWA. 
    #It gathers the data and multiply it based on the number of sessions with this subject. The product will then be divided with the total sum of sessions in order to get the GWA.
    all_grades = (Science*5 + Math*5 + English*5 + Philosophy*3 + Filipino*3 + 
                    ICT*2 + TLE*2 + CAT*2 + PE*1 + VE*1 + Music_Arts*1)
    amt_of_Ses = (5*3) + (3*2) + (2*3) + (1*3)
    gwa = all_grades/amt_of_Ses


    #F-STRING
    #The numbers enclosed in brackets are index of the subjects. .0f makes sure that there are no decimal places in the user's inputted data.
    summary = f"""{subjects[0]}: {Science:.0f}
    \n{subjects[1]}: {Math:.0f}
    \n{subjects[2]}: {English:.0f}
    \n{subjects[3]}: {Philosophy:.0f}
    \n{subjects[4]}: {Filipino:.0f}
    \n{subjects[5]}: {ICT:.0f}
    \n{subjects[6]}: {TLE:.0f}
    \n{subjects[7]}: {CAT:.0f}
    \n{subjects[8]}: {PE:.0f}
    \n{subjects[9]}: {VE:.0f}
    \n{subjects[10]}: {Music_Arts:.0f}"""
    
    #This area will display the results once the user filled up everything and clicked the button.
    display(f'Name: {first_name} {last_name}', target="student_info")
    display(summary, target="allGrades")
    display(f'Your general weighted average is {gwa:.2f}', target='finalGWA')

#This code below was basically copy and pasted from my Skills Test. The button function here is to select a club and get its info.

def club_info_show(e):
    club_selected = document.getElementById("clubs_selection").value

    # if statement below ensures that the user chose a club in order to display the information
    if not club_selected or club_selected == "":
        display("Please select a club to view information.", target="chosen_club", append=False)
        return


    #listed below are dictionaries with different values assigned to common keys in each variable.
    c_Advisors = {"Marching Band": "Mr. Emilio Alumno",
                    "Glee Club": "Mr. Denver Martin",
                    "Dance Club": "Mr. Alfred Cases",
                    "Math Club": "Mr. Alfred Cases",
                    "Science Club": "Ms. Jameelyn Maramag",
                    "Social Science Club": "Mr. Roberto Lim",
                    "Communications Arts Club": "Ms. Yannis Fernandez",
                    "COCC Club": "SSgt. Jemima David PA (Res)",
                    "Volleyball Varsity": "Mr. Adrian Ruiz",
                    "Basketball Varsity": "Mr. Adrian Ruiz"
                    }

    c_Time = {"Marching Band": "Tuesday and Wednesday 03:00-4:30 PM",
                    "Glee Club": "Monday 03:00- 05:00 PM",
                    "Dance Club": "Tuesday 03:00 - 05:00 PM",
                    "Math Club": "Monday 02:30- 03:00 PM",
                    "Science Club": "Tuesday  03:00 - 04:00 PM",
                    "Social Science Club": "Tuesday 03:00 - 4:00 PM",
                    "Communications Arts Club": "Wednesday 03:00 - 04:00 PM, Friday 03:00 - 04:00 PM",
                    "COCC Club": "Wednesday 02:30 -04:30 PM",
                    "Volleyball Varsity": "Wednesday 03:00 - 04:00 PM",
                    "Basketball Varsity": "Monday 03:00 - 04:00 PM"}
    
    c_Location = {"Marching Band": "Band Room",
                    "Glee Club": "High School Music Room",
                    "Dance Club": "Teatro Preciosa",
                    "Math Club": "Room 404",
                    "Science Club": "Room 404",
                    "Social Science Club": "Room 409",
                    "Communications Arts Club": "Room 406",
                    "COCC Club": "Quadrangle/Teatro Preciosa",
                    "Volleyball Varsity": "Quadrangle",
                    "Basketball Varsity": "Quadrangle"}

    c_desc = {"Marching Band": "For people interested in instruments and performances",
                    "Glee Club": "For people talented in singing and performing on stage",
                    "Dance Club": "For people interested in developing flexibility, technique, and coordination, and performing on-stage",
                    "Math Club": "For people interested in numbers and competitions",
                    "Science Club": "For people interested in hands-on experience with science",
                    "Social Science Club": "For people interested in debates",
                    "Communications Arts Club": "For people interested in hosting, editing, documenting, and performing",
                    "COCC Club": "For disciplined students who want to practcie their leadership skills and team coordination",
                    "Volleyball Varsity": "For people who loves volleyball",
                    "Basketball Varsity": "For people who loves shooting balls in hoops"}

    C_MemberCount = {"Marching Band": "25",
                    "Glee Club": "20",
                    "Dance Club": "25",
                    "Math Club": "12",
                    "Science Club": "18",
                    "Social Science Club": "12",
                    "Communications Arts Club": "20",
                    "COCC Club": "12",
                    "Volleyball Varsity": "20",
                    "Basketball Varsity": "15"}
    
    # the code below is the if-condition, marking all the variables inside the list as category: academic. Variables that are not part of the list are marked as Non-Academic.
    academic_clubs = ["Math Club", "Science Club", "Social Science Club", "Communications Arts Club"]
    category = "Academic" if club_selected in academic_clubs else "Non-Academic"

    # the code below is the template or guide the output will follow through. Variables inside the curly brackets will display the output from the dictionaries I made, depending on what club the user picked.
    chosen_club = f"""
    \nClub: {club_selected}
    \nMeeting time: {c_Time[club_selected]}
    \nLocation: {c_Location[club_selected]}
    \nNumber of members: {C_MemberCount[club_selected]}
    \nAdvisor: {c_Advisors[club_selected]}
    \nCategory: {category}
    \nDescription: {c_desc[club_selected]}
    """
    
    # code below displays the output
    display(chosen_club, target="chosen_club", append=False)
    print(chosen_club)


