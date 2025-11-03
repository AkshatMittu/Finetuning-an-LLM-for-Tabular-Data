import pandas as pd
import numpy as np
import os
import random

# np.random.seed(42)

# N = 1500

def generate_data(N=1500):
    np.random.seed(42)
    random.seed(42)

    age = np.clip(np.random.normal(30, 10, N).astype(int), 18, 65)

    employment = [] 
    for a in age:
        if a < 22:
            employment.append(np.random.uniform(0, 3))
        elif a < 30:
            employment.append(np.random.uniform(3, 10))
        elif a < 45:
            employment.append(np.random.uniform(5, 20))
        else:
            employment.append(np.random.uniform(10, 30))
    employment = np.array(employment)

    move_freq = np.random.normal(1/4, 0.05, len(age)) 
    move_freq *= np.clip(1 - (age - 20) / 100, 0.2, 1)
    residence_since = np.clip(np.random.exponential(1 / move_freq), 1, 10).astype(int)

    housing = []
    for rs in residence_since:
        if rs < 2:
            housing.append(np.random.choice(['rent', 'own'], p=[0.7, 0.3]))
        elif rs < 5:
            housing.append(np.random.choice(['rent', 'own'], p=[0.4, 0.6]))
        else:
            housing.append(np.random.choice(['rent', 'own'], p=[0.2, 0.8]))
            
    property_magnitude = []
    for h in housing:
        if h == 'rent':
            property_magnitude.append(np.random.choice(['life_insurance', 'car', 'no_property'], p=[0.1, 0.5, 0.4]))
        else:
            property_magnitude.append(np.random.choice(['real_estate', 'car', 'life_inurance','no_property'], p=[0.2, 0.3, 0.4, 0.1]))

    income = []
    for a, e in zip(age, employment):
        if a < 22:
            income.append(np.random.normal(20000, 5000))
        elif a < 30:
            income.append(np.random.normal(50000 + e * 2000, 10000))
        elif a < 45:
            income.append(np.random.normal(70000 + e * 3000, 15000))
        else:
            income.append(np.random.normal(60000 + e * 2500, 20000))
            
    checkings = []
    for inc in income:
        if inc < 30000:
            checkings.append(np.random.choice(['low_balance', 'medium_balance', 'high_balance', 'no_account'], p=[0.45, 0.35, 0.05, 0.15]))
        elif inc < 60000:
            checkings.append(np.random.choice(['low_balance', 'medium_balance', 'high_balance', 'no_account'], p=[0.15, 0.45, 0.35, 0.05]))
        else:
            checkings.append(np.random.choice(['low_balance', 'medium_balance', 'high_balance', 'no_account'], p=[0.05, 0.25, 0.65, 0.05])) 
            
    savings = []
    for chk in checkings:
        if chk == 'no_account':
            savings.append(np.random.choice(['low_balance', 'medium_balance', 'high_balance', 'no_account'], p=[0.10, 0.05, 0.00, 0.85]))
        elif chk == 'low_balance':
            savings.append(np.random.choice(['low_balance', 'medium_balance', 'high_balance', 'no_account'], p=[0.60, 0.25, 0.05, 0.10]))
        elif chk == 'medium_balance':
            savings.append(np.random.choice(['low_balance', 'medium_balance', 'high_balance', 'no_account'], p=[0.25, 0.50, 0.20, 0.05]))
        else:
            savings.append(np.random.choice(['low_balance', 'medium_balance', 'high_balance', 'no_account'], p=[0.10, 0.30, 0.55, 0.05]))
            
    purpose = []
    purpose = np.random.choice(['car', 'business', 'education', 'repairs', 'vacation', 'furniture'], p=[0.25, 0.15, 0.1, 0.2, 0.1, 0.2], size=N)

    duration = []
    for p in purpose:
        if p == 'car':
            duration.append(np.random.normal(24, 6))
        elif p == 'business':
            duration.append(np.random.normal(36, 12))
        elif p == 'education':
            duration.append(np.random.normal(48, 12))
        elif p == 'repairs':
            duration.append(np.random.normal(12, 4))
        elif p == 'vacation':
            duration.append(np.random.normal(6, 2))
        else:
            duration.append(np.random.normal(18, 6))
            
    credit_amount = []
    for inc, dur, purp in zip(income, duration, purpose):
        base = max(np.random.normal(0.15 * inc, 2000), 0)

        if purp == 'car':
            factor = np.random.uniform(1.0, 1.5)
        elif purp == 'business':
            factor = np.random.uniform(1.5, 2.5)
        elif purp == 'education':
            factor = np.random.uniform(1.2, 2.0)
        elif purp == 'repairs':
            factor = np.random.uniform(0.5, 1.0)
        elif purp == 'vacation':
            factor = np.random.uniform(0.5, 0.9)  
        else:  
            factor = np.random.uniform(0.5, 1.0)
            
        amt = np.clip(base * factor * (1 + (dur - 24)/24), 500, 80000)
        credit_amount.append(amt)
        
    installment_commitment = []
    for amt, dur, inc in zip(credit_amount, duration, income):
        monthly_payment = amt / np.clip(dur, 6, None)
        ratio = monthly_payment / (inc / 12)
        installment_commitment.append(np.clip(ratio * np.random.uniform(0.8, 1.2), 0.05, 0.6))
        
    credit_history = []
    for a, e, chk, sav in zip(age, employment, checkings, savings):
        score = 0
        if a > 30: score += 1
        if e > 5: score += 1
        if chk in ['medium_balance', 'high_balance']: score += 1
        if sav in ['medium_balance', 'high_balance']: score += 1

        if score <= 1:
            credit_history.append(np.random.choice(['critical/other existing credit', 'delayed previously'], p=[0.7, 0.3]))
        elif score == 2:
            credit_history.append(np.random.choice(['delayed previously', 'existing paid'], p=[0.4, 0.6]))
        elif score == 3:
            credit_history.append(np.random.choice(['existing paid', 'all paid'], p=[0.3, 0.7]))
        else:
            credit_history.append(np.random.choice(['all paid', 'no credits/all paid'], p=[0.7, 0.3]))


    credit_risk = []

    # for inc, ic, hist, inst, dur, purp in zip(income, credit_amount, credit_history, installment_commitment, duration, purpose):
    #     risk_score = 0
        
    
    #     if inst > 0.4:
    #         risk_score += 2
    #     elif inst > 0.3:
    #         risk_score += 1

    #     if hist in ['critical/other existing credit', 'delayed previously']:
    #         risk_score += 2
    #     elif hist in ['existing paid']:
    #         risk_score += 1

    #     if ic / inc > 1.5:
    #         risk_score += 1

    #     if purp in ['business', 'vacation']:
    #         risk_score += 1
            
    #     if dur > 48:
    #         risk_score += 1

    #     if risk_score >= 3:
    #         credit_risk.append('bad')
    #     else:
    #         credit_risk.append('good')


    credit_risk = []

    for inc, ic, hist, inst, dur, purp in zip(income, credit_amount, credit_history, installment_commitment, duration, purpose):
        risk_score = 0
        
        if inst > 0.35:
            risk_score += 2
        elif inst > 0.25:
            risk_score += 1

        if hist in ['critical/other existing credit', 'delayed previously']:
            risk_score += 2
        elif hist in ['existing paid']:
            risk_score += 1

        if ic / inc > 1.2:
            risk_score += 1

        if purp in ['business', 'vacation']:
            risk_score += 1

        if dur > 36:
            risk_score += 1
            
        if risk_score >= 2:
            credit_risk.append('bad')
        else:
            credit_risk.append('good')

            
    data = pd.DataFrame({
        'age': age,
        'employment_years': employment.astype(int),
        'residence_since': residence_since,
        'housing': housing,
        'property_magnitude': property_magnitude,
        'income': np.clip(np.array(income), 10000, None).astype(int),
        'checking_status': checkings,
        'savings_status': savings,
        'credit_history': credit_history,
        'purpose': purpose,
        'credit_amount': np.array(credit_amount).astype(int),
        'duration': np.clip(np.array(duration), 4, None).astype(int),
        'installment_commitment': np.array(installment_commitment),
        'credit_risk': credit_risk
    })

#     print(data.head())
    print("\nClass distribution:")
    print(data['credit_risk'].value_counts(normalize=True))
    
    return data