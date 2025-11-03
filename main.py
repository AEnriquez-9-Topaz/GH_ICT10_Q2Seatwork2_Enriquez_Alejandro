from pyscript import display, document

# Grades Form
def gradesform(e):
    document.getElementById("output").innerHTML = ""  # clearing the output field

    # Read inputs first
    English = float(document.getElementById("English_score").value or 0)
    Science = float(document.getElementById("Science_score").value or 0)
    Math = float(document.getElementById("Math_score").value or 0)
    Filipino = float(document.getElementById("Filipino_score").value or 0)
    PE = float(document.getElementById("PE_score").value or 0)
    ICT = float(document.getElementById("ICT_score").value or 0)

    Firstname = document.getElementById("name_F").value
    Lastname = document.getElementById("name_L").value

    # Subject Units and Scores
    Units = (5, 5, 5, 3, 1, 2)
    Subjects = (English, Science, Math, Filipino, PE, ICT)

    # Calculate weighted scores using correct indexing
    English_fin = Subjects[0] * Units[0]
    Science_fin = Subjects[1] * Units[1]
    Math_fin = Subjects[2] * Units[2]
    Filipino_fin = Subjects[3] * Units[3]
    PE_fin = Subjects[4] * Units[4]
    ICT_fin = Subjects[5] * Units[5]

    total = (English_fin + Science_fin + Math_fin + Filipino_fin + PE_fin + ICT_fin) / sum(Units)

    # Validating if they completed the input field
    if not Firstname or not Lastname:
        display("Please fill out personal details", target="output")
        return

    if (English + Science + PE + Math + ICT + Filipino) == 0:
        display("Fill grades in", target="output")
        return

    # Displays
    display(
        f"Hello, {Firstname} {Lastname}! Here is your grade total: Your total grade average is: {round(total, 2)}",
        target="output"
    )
    display(
        f"Your Science score is: {Science}, Your English score is: {English}, Your Math score is: {Math}, Your Filipino score is: {Filipino}, Your PE score is: {PE}, Your ICT score is: {ICT}",
        target="output2"
    )
    
    