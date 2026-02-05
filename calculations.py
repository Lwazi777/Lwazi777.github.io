UIF_CEILING = 17712


def calculateUIF(grossSalary):
    if grossSalary > 17712:
        grossSalary = 17712
        
    TotalUif = grossSalary * 0.02
    
    return TotalUif



def calculate_uif_payout(monthlySalary,monthsWorked):
    creditDays = (monthsWorked*30)/4 
    if creditDays > 365:
        creditDays = 365   
   
    
    if monthlySalary > 17712:
        monthlySalary = 17712
        
    dailyIncome = (monthlySalary*12)/365
    
    irr = 29.2 + (7173.92/(232.92+dailyIncome))
    
    DBA = dailyIncome * (irr/100)
     
    totalBenefitAmount = DBA * creditDays
    
    
    return [totalBenefitAmount,creditDays]



    
    
