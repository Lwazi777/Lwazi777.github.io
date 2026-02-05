


def calculate_tax(annualGrossIncome, age, medicalAid, monthlyPension,deductions):

    
    annualUif = annualGrossIncome * 0.1
    
    if annualUif > 2125:
        annualUif = 2125
        
    taxable_income = annualGrossIncome - ((monthlyPension * 12) +  deductions)
    
    if taxable_income <= 237100:
        tax = taxable_income * 0.18
        
    elif taxable_income > 237100 and taxable_income <= 370500:
        tax = 42678 + (taxable_income - 237100) * 0.26
        
    elif taxable_income > 370500 and taxable_income <= 512800:
        tax = 77362 + (taxable_income - 370500) * 0.31
        
    elif taxable_income > 512800 and taxable_income <= 673000:
        tax = 121475 + (taxable_income - 512800) * 0.36
        
    elif taxable_income > 673000 and taxable_income <= 857900:
        tax = 179147 + (taxable_income - 673000) * 0.39
        
    elif taxable_income > 857900 and taxable_income <= 1817000:
        tax = 251258 + (taxable_income - 857900) * 0.41
    else:
        tax = 644489 + (taxable_income - 1817000) * 0.45

    # 3. Apply rebate(s) based on age
    # Primary rebate:
    rebate = 17235
    # Secondary / tertiary if applicable:
    if age >= 65 and age < 75:
        rebate += 9444
    elif age >= 75:
        rebate += 9444 + 3145

    tax = tax - rebate


    # 4. Subtract medical-aid credits (if provided)
    tax = tax - (medicalAid * 12) 
    
    
    if tax < 0:
        tax = 0

    # 5. Return tax and net income
    net_income =  annualGrossIncome - (tax + annualUif + deductions + (monthlyPension*12))
    
    if net_income < 0:
        net_income = 0
        
        
    return tax, net_income
