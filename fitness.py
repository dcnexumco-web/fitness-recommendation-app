print('FITNESS CORP')
print("The Jorney Of a Thousand Steps Begins with One Step.")


User_name = input('Enter your name: ')

print(f"WELCOME TO THE FITNESS APP, {User_name}!")
print(f"{User_name}, Congratulation on taking the first step towards a healther lifestyle!!!")
print(f"{User_name}, please provide the following information so we can determine your fitness level and recommend a workout plan for you")


#USER AGE
User_age = int(input('Enter your age: '))
print(f"{User_name}, please confirm you are {User_age} years old")

#USER GENDER
User_gender = input('Enter your gender (male/female): ')
print(f"{User_name}, please confirm that you are a , {User_gender}")

#BMI DETAILS
Weight = float(input("Enter your weight in kg: "))
Height = float(input("Enter your height in meters: "))

#BMI CALCULATION
BMI = Weight / (Height ** 2)    
bmi = round(BMI, 2)
print('BMI=', bmi)

#UNDERWEIGHT
if bmi < 18.5:
    print(f"{User_name} you are underweight.") 

    if User_age < 18 and User_gender.lower() == "male":
        print("""
Fitness Plan:
Light strength training
Push-ups
Squats
3 sessions weekly

Food Plan:
More protein
More healthy calories
Milk, eggs, beans
        """)
    
    elif User_age < 18 and User_gender.lower() == "female":
        print("""
    
Fitness Plan:
Light strength training
Stretching exercises
Yoga

Food Plan:
More protein
Fruits and vegetables
Healthy snacks
        """)
    

    elif User_age >= 18 and User_gender.lower() == "male":
        print("""
Fitness Plan:
Strength training
Muscle-building workouts
Resistance training

Food Plan:
High-protein meals
Healthy carbohydrates
Adequate water
        """)
    
    elif User_age >= 18 and User_gender.lower() == "female":
        print("""
Fitness Plan:
Strength training
Flexibility exercises
Light cardio

Food Plan:
Balanced diet
Protein-rich foods
Healthy fats
        """)

#NORMAL WEIGHT

elif 18.5 <= bmi < 24.9:
    print(f"{User_name} you have a normal weight.")


    if User_age < 18 and User_gender.lower() == "male":
        print("""
Fitness Plan:
Sports
Running
Strength exercises

Food Plan:
Balanced meals
Protein and vegetables
        """)
    elif User_age < 18 and User_gender.lower() == "female":
        print("""
Fitness Plan:
Dancing
Jogging
Stretching

Food Plan:
Balanced nutrition
Fruits and vegetables
        """)

    elif User_age >= 18 and User_gender.lower() == "male":
        print("""
Fitness Plan:
Gym workouts
Cardio
Strength training

Food Plan:
Maintain balanced diet
Adequate protein
        """)

    elif User_age >= 18 and User_gender.lower() =="female":
        print("""
Fitness Plan:
Cardio
Strength training
Flexibility exercises

Food Plan:
Balanced meals
Plenty of water
        """)


#OVERWEIGHT
elif 25 <= bmi  < 29.9:
    print(f"{User_name} you  are overweight.")
    
    if User_age < 18 and User_gender.lower() == "male":
        print("""
Fitness Plan:
Walking
Cycling
Light jogging

Food Plan:
Reduce sugary snacks
More vegetables
        """)

    elif User_age < 18 and User_gender.lower() == "female":
        print("""
Fitness Plan:
Walking
Dancing
Cardio activities

Food Plan:
Healthy snacks
Less junk food
        """)

    elif User_age >= 18 and User_gender.lower() == "male":
        print("""
Fitness Plan:
Cardio 4-5 times weekly
Weight training
Running

Food Plan:
Portion control
Reduce sugar
        """)
    
    elif User_age >= 18 and User_gender.lower() == "female":
        print("""
Fitness Plan:
Cardio exercises
Walking or jogging
Cycling
4 to 5 workout sessions per week

Food Plan:
Reduce sugary foods
Reduce soft drinks
Increase vegetables
Portion control

    """)



else: 
    print(f"{User_name} you are obese.")

    if User_age < 18 and User_gender.lower() == "male":
        print("""
Fitness Plan:
Daily walking
Beginner exercises
Supervised activities

Food Plan:
Healthy meals
Eliminate soft drinks
        """)

    elif User_age < 18 and User_gender.lower() == "female":
        print("""
Fitness Plan:
Walking
Low-impact cardio
Stretching

Food Plan:
Fruits and vegetables
Reduce sugary foods
        """)
    

    elif User_age >= 18 and User_gender.lower() == "male":
        print("""
Fitness Plan:
Walking
Swimming (if available)
Low-impact workouts

Food Plan:
Calorie control
Healthy protein sources
        """)
    
    elif User_age >= 18 and User_gender.lower() == "female":
        print("""
Fitness Plan:
Walking
Low-impact cardio
Flexibility training

Food Plan:
Portion control
More vegetables
Adequate hydration
        """)
    

print("Thank you for using Fitness corp", User_name, "Stay Fit and Stay Active")
    
   