from toolbox import app,render_template
from flask import request
from toolbox.calculations import calculateUIF,calculate_uif_payout
from toolbox.fuel_calculations import fuel_calculator
from toolbox.Tax_calculations import calculate_tax



@app.route('/')
@app.route('/layout')
def layout():
    return render_template('layout.html')


@app.route('/uif_form',methods=['POST','GET'])
def uif_form():
    
    creditDays = 365

    
    monthlySalary = float(request.form.get('monthlySalary',30000))
    monthsWorked = float(request.form.get('monthsWorked',12))
    uifContribution = round(calculateUIF(monthlySalary))
    uifPayout,creditDays = calculate_uif_payout(monthlySalary,monthsWorked)
    uifPayout = round(uifPayout,2)
    duration = round(creditDays/30)
    monthly_payout = round(uifPayout/duration,2)
    return render_template('uif_form.html', uifContribution = uifContribution,uifPayout = uifPayout,
                           monthlyPayOut=monthly_payout, duration = duration)
    

    
@app.route('/fuel_form',methods = ['POST','GET'])
def fuel_form():
    totalCost = 0
    litresNeeded = 0
    
    distance = float(request.form.get('distance',0))
    fuelConsumption = float(request.form.get('fuelConsumption',0))
    fuelPrice = float(request.form.get('fuelPrice',0))
    
    litresNeeded,totalCost=fuel_calculator(distance,fuelConsumption,fuelPrice)
    return render_template('fuelCalculator_form.html',totalCost = totalCost,litresNeeded = litresNeeded)


@app.route('/tax_form',methods = ['POST','GET'])
def tax_form():
    
    netIncome = 0
    tax = 0
    
    grossIncome = float(request.form.get('grossIncome',0))
    age = float(request.form.get('age',0))
    medicalAid = float(request.form.get('medicalAid',0))
    retirementDeductions = float(request.form.get('retirementDeductions',0))
    extraDeductions = float(request.form.get("extraDeductions",0))
    tax,netIncome=calculate_tax(annualGrossIncome=grossIncome,age=age
                                ,monthlyPension=retirementDeductions,deductions=extraDeductions
                                ,medicalAid=medicalAid)
    
    return render_template('taxCalculator.html',tax = tax,netIncome = netIncome)


@app.route('/aboutUs')
def aboutUs():
    return render_template('aboutUs.html')

@app.route('/privacyPolicy')
def privacyPolicy():
    return render_template('privacyPolicy.html')

@app.route('/contactUs')
def contactUs():
    return render_template('contactUs.html')