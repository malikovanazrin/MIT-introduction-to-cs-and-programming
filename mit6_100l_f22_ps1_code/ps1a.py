## 6.100A PSet 1: Part A
## Name: Nazrin Malikova
## Time Spent:
## Collaborators:

##################################################################################
## Get user input for yearly_salary, portion_saved and cost_of_dream_home below ##
##################################################################################
yearly_salary = float(input("Enter your annual salary: "))
portion_saved = float(input("Enter how much portion of your salary you want to save (write in decimal form, ex: 0.15 instead of 15%): "))
cost_of_dream_home = float(input("Enter your cost of dream home: "))

#########################################################################
## Initialize other variables you need (if any) for your program below ##
#########################################################################
#monthly_salary = yearly_salary/12
#monthly_saving = monthly_salary*portion_saved
r = 0.05
#monthly_r = r/12
portion_down_payment = 0.25
total_down_payment = cost_of_dream_home*portion_down_payment
amount_saved = 0
months = 0

###############################################################################################
## Determine how many months it would take to get the down payment for your dream home below ## 
###############################################################################################

while amount_saved < total_down_payment:
    amount_saved = amount_saved*(1+r/12)+yearly_salary/12*portion_saved #????
    months = months + 1

if months > 1:
    print("You need", months, "months to save up for the down payment")
else:
    print("You need", months, "month to save up for the down payment")







