x=int(input("Enter a number: "))
electril_bill_without_vat_WithoutDemandCharge=0;
#50electril_bill_without_vat_demandCharge=0;
electril_bill_with_vat_DemandCharge=50

demand_charge=50
if x<=0:
    if x==0:
        electril_bill_without_vat_WithoutDemandCharge=0
        print("Electric bill without VAT and Demand Charge: ",electril_bill_without_vat_WithoutDemandCharge)
    else:
        print("Invalid Input")
elif x<=75:
    electril_bill_without_vat_WithoutDemandCharge=x*5
    print(" in 1-75 Electric bill without VAT and Demand Charge: ",electril_bill_without_vat_WithoutDemandCharge)
    electril_bill_without_vat_demandCharge=demand_charge+electril_bill_without_vat_WithoutDemandCharge
    electril_bill_with_vat_DemandCharge=(electril_bill_without_vat_demandCharge*0.05)+electril_bill_without_vat_demandCharge
    print("Electric bill with VAT and Demand Charge: ",electril_bill_with_vat_DemandCharge)
elif x<=200:
    
    #print(" in 76-200 Electric bill without VAT and Demand Charge: ",electril_bill_without_vat_WithoutDemandCharge)
    a=(75*5)
    print(" in 1-75 Electric bill without VAT and Demand Charge: ",a)
    b=((x-75)*7)
    print(" in 76-200 Electric bill without VAT and Demand Charge: ",b)
    electril_bill_without_vat_WithoutDemandCharge=a+b
    electril_bill_without_vat_demandCharge=demand_charge+electril_bill_without_vat_WithoutDemandCharge
    electril_bill_with_vat_DemandCharge=(electril_bill_without_vat_demandCharge*0.05)+electril_bill_without_vat_demandCharge
    print("Electric bill with VAT and Demand Charge: ",electril_bill_with_vat_DemandCharge)
elif x<=300:
    a=(75*5)
    print(" in 1-75 Electric bill without VAT and Demand Charge: ",a)
    b=(125*7)
    print(" in 76-200 Electric bill without VAT and Demand Charge: ",b)
    c=((x-200)*8)
    print(" in 201-300 Electric bill without VAT and Demand Charge: ",c)
    electril_bill_without_vat_WithoutDemandCharge=(a+b+c)
    electril_bill_without_vat_demandCharge=demand_charge+electril_bill_without_vat_WithoutDemandCharge
    electril_bill_with_vat_DemandCharge=(electril_bill_without_vat_demandCharge*0.05)+electril_bill_without_vat_demandCharge
    print("Electric bill with VAT and Demand Charge: ",electril_bill_with_vat_DemandCharge)

else:  
    a=(75*5)
    print(" in 1-75 Electric bill without VAT and Demand Charge: ",a)
    b=(125*7)
    print(" in 76-200 Electric bill without VAT and Demand Charge: ",b)
    c=((x-200)*8)
    print(" in 201-300 Electric bill without VAT and Demand Charge: ",c)
    d=((x-300)*10)
    print(" in 301-Above Electric bill without VAT and Demand Charge: ",d)
    electril_bill_without_vat_WithoutDemandCharge=a+b+c+d
    electril_bill_without_vat_demandCharge=demand_charge+electril_bill_without_vat_WithoutDemandCharge
    electril_bill_with_vat_DemandCharge=(electril_bill_without_vat_demandCharge*0.05)+electril_bill_without_vat_demandCharge
    print("Electric bill with VAT and Demand Charge: ",electril_bill_with_vat_DemandCharge)
