from pyscript import document, display

def general_weighted_average(e):
    # It takes the students name and grades from the HTML form.
    firstname = str(document.getElementById("first_name").value)
    lastname = str(document.getElementById("last_name").value)

    science = float(document.getElementById("science").value)
    english = float(document.getElementById("english").value)
    math = float(document.getElementById("math").value)
    socialstudies = float(document.getElementById("socialstudies").value)
    filipino = float(document.getElementById("filipino").value)
    ict = float(document.getElementById("ict").value)

    # this is a tuple index, used to assign values to the variables.
    subjects = ['Science', 'Math', 'English', 'Social Studies', 'Filipino', 'ICT']

    # this is used to calculate the student's grades.
    weighted_sum = (science * 5 + math * 5 + english * 5 + socialstudies * 4 + filipino * 3 + ict * 2)
    total_units = (5 * 3) + 4 + 3 + 2
    gwa = weighted_sum / total_units


     # this takes the subject grades using the tuple index.
    summary = f"""{subjects[0]}: {science: .0f}
    {subjects[1]}: {english: .0f}
    {subjects[2]}: {math: .0f}
    {subjects[3]}: {socialstudies: .0f}
    {subjects[4]}: {filipino: .0f}
    {subjects[5]}: {ict: .0f}

        """
    
    # this allows all the values inputted by the student to show up.
    display(F'Name: {firstname} {lastname}', target="student_info")
    display(summary, target='summary')
    display(f'Your general weighted average is {gwa:.2f}', target='output')