import bs4


#with open("aapl-20250927.htm", "r", encoding="utf-8", errors="ignore") as htmlFile:
    #html_content = htmlFile.read() this manually looked for the apple 10k

fileName = input("Enter 10-K filename: ") #

with open(fileName, "r", encoding="utf-8", errors="ignore") as htmlFile:
    html_content = htmlFile.read()


testParser = bs4.BeautifulSoup(html_content, "html.parser")

#netIncome = "Net Income"

#positionIncomeStatement = html_content.find("income_statement")
importantValues = { 

    "Revenue": [ # feel free to add more to the list if a random company decides to match the xrbl tag for the value with another random xrbl tag lol
        "us-gaap:RevenueFromContractWithCustomerExcludingAssessedTax", # ifferent companies use different tags for revenue
        "us-gaap:Revenues",
        "us-gaap:SalesRevenueNet"
    ],
    
    #"Cost of Revenue": "us-gaap:CostOfRevenue", None, calculated not found
    "Gross Profit": ["us-gaap:GrossProfit"],
    "Operating Income": ["us-gaap:OperatingIncomeLoss"],
    "Net Income": ["us-gaap:NetIncomeLoss"],

    "Cash": ["us-gaap:CashAndCashEquivalentsAtCarryingValue"],
    "Total Assets": ["us-gaap:Assets"],
    "Total Liabilities": ["us-gaap:Liabilities"],
    "Stockholders Equity": ["us-gaap:StockholdersEquity"],

    "Operating Cash Flow": ["us-gaap:NetCashProvidedByUsedInOperatingActivities"],
    "Capital Expenditures": ["us-gaap:PaymentsToAcquirePropertyPlantAndEquipment"],
    #"Free Cash Flow": None, calculated not found

    "Long Term Debt": ["us-gaap:LongTermDebt"],
    "Research and Development": ["us-gaap:ResearchAndDevelopmentExpense"],
    "Shares Outstanding": ["us-gaap:CommonStockSharesOutstanding"],
    "EPS Basic": ["us-gaap:EarningsPerShareBasic"],
    "EPS Diluted": ["us-gaap:EarningsPerShareDiluted"],
    "Income Tax Expense": ["us-gaap:IncomeTaxExpenseBenefit"],
    "Pre Tax Income": ["us-gaap:IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest"],

    "CommonStock/Outstanding Shares": ["dei:EntityCommonStockSharesOutstanding"],
    "MarketAbleSecurities Current": ["us-gaap:MarketableSecuritiesCurrent"],

    "Operating Lease Liabilities": ["us-gaap:OperatingLeaseLiability"],
    "Non Current Long Term Debt": ["us-gaap:LongTermDebtNoncurrent"],
    "Current Portion Long Term Debt": ["us-gaap:LongTermDebtCurrent"],
    "Short Term Credit Facilities/Short Term Debt": ["us-gaap:ShortTermBorrowings"],
    "Finance Lease Liabilities": ["us-gaap:FinanceLeaseLiability"],
    "Restricted Stock Units (RSU)": ["us-gaap:ShareBasedCompensationArrangementByShareBasedPaymentAwardEquityInstrumentsOtherThanOptionsNonvestedNumber"],

}



Seen = []
results = {}

#for tags in testParser.find_all():
   # if tags.get("name") == "us-gaap:NetIncomeLoss":
       # dateReference = tags.get("contextref") # gets c-# and assigns it to variable
       # date=testParser.find(id=dateReference)

        #startDate = date.find("xbrli:startdate")
        #endDate = date.find("xbrli:enddate")

        #info = (
            #startDate.text,
            #endDate.text,
            #tags.text,

        #)

        #if info in netIncomeLossSeen:
            #continue

        #netIncomeLossSeen.append(info)

        #scaleNumberSize = tags.get("scale")

        #if scaleNumberSize == "3":
            #scaleName = "Thousands"
        #elif scaleNumberSize == "6":
            #scaleName = "Millions"
        #elif scaleNumberSize == "9":
            #scaleName = "Billions"
        #else:
            #scaleName = "unknown"

    #print((tags.get("name")))
        #print("Fact ID: ", tags.get("id"))
        #print("ContextRef:", tags.get("contextref"))
        #print("Date: ", startDate.text, "to",endDate.text)
        #print("End Date: ", endDate.text)

        #print(date)
        #print(tags.text)
        #print(tags.attrs)
        #print(tags.attrs)

        #print("Net Income Loss: ", tags.text, scaleName)
        #print("_" * 50)
    
for label, xbrlName in importantValues.items():

    if xbrlName is None:
        continue

    #print(label)
    #print(xbrlName)
    #print("_" * 50)

    for tags2 in testParser.find_all(attrs={"name": xbrlName}):

        cleanTheText = tags2.text.strip().replace(",", "").replace("(", "").replace(")", "")
        

        #if not cleanTheText.isdigit(): it worked but EPS was stored as 7.00 a decminal number. So when cleanTheText removed the decimal and turned it into a string it didnt remove the decimal so it isdigit() returned true for eps
            #continue

        try:
            value = float(cleanTheText) # turns the string number into a float number
        except ValueError:
            continue

        dateReference = tags2.get("contextref") # gets c-# and assigns it to variable
        date=testParser.find(id=dateReference)
        

        if date is None:
            print("Could not find context:", dateReference)
            continue

        segment = date.find("xbrli:segment")

        

        if segment:
            continue

        startDate = date.find("xbrli:startdate")
        endDate = date.find("xbrli:enddate")
        instantDate = date.find("xbrli:instant")

        if endDate:
            startText = startDate.text if startDate else "Instant"
            endText = endDate.text
        elif instantDate:
            startText = "Instant"
            endText = instantDate.text
        else:
            continue

        info = (
            label.strip(),
            startText,
            endText,
            tags2.text.strip(),
        )

        if info in Seen:
            continue

        Seen.append(info)

        scaleNumberSize = tags2.get("scale")

        scaleNumberSize = tags2.get("scale")

        if scaleNumberSize == "3":
            scaleName = "Thousands"
            scaledValue = value * 1_000
        elif scaleNumberSize == "6":
            scaleName = "Millions"
            scaledValue = value * 1_000_000
        elif scaleNumberSize == "9":
            scaleName = "Billions"
            scaledValue = value * 1_000_000_000
        else:
            scaleName = "Actual"
            scaledValue = value

        if startDate:
            print("Date: ", startDate.text, "to",endDate.text)
        elif instantDate:
            print("Date:", instantDate.text)
        else:
            print("error")
            

        

        

        #value = float(cleanTheText) # turns the string number into a float number

        results [(label, endText)] = value

        #print("Context:", dateReference) testing where the the value is coming from
       
        print(label,":" , tags2.text.strip(), scaleName)
        print("_" * 50)
        
        #print("Original:", tags2.text.strip())
        #print("Cleaned:", cleanTheText)
        #print("Stored value:", value)

        
print("\nCALCULATED VALUES")
print("_" * 50)

processedDates = set()

for label, endDate in results:

    if endDate in processedDates:
        continue

    processedDates.add(endDate)

    revenue = results.get(("Revenue", endDate))
    grossProfit = results.get(("Gross Profit", endDate))

    if revenue and grossProfit:
        print("Date:", endDate)
        print("Cost of Revenue:", revenue - grossProfit, "Millions")
        print("_" * 50)

    operatingCashFlow = results.get(("Operating Cash Flow", endDate))
    capitalExpenditures = results.get(("Capital Expenditures", endDate))

    if operatingCashFlow and capitalExpenditures:
        print("Date:", endDate)
        print("Free Cash Flow:", operatingCashFlow - capitalExpenditures, "Millions")
        print("_" * 50)


print("\nRATIO VALUES")
print("_" * 50)

dates = sorted(set(endDate for label, endDate in results), reverse=True)

for endDate in dates:
    revenue = results.get(("Revenue", endDate))
    grossProfit = results.get(("Gross Profit", endDate))
    operatingIncome = results.get(("Operating Income", endDate))
    netIncome = results.get(("Net Income", endDate))
    totalAssets = results.get(("Total Assets", endDate))
    totalLiabilities = results.get(("Total Liabilities", endDate))
    equity = results.get(("Stockholders Equity", endDate))

    print("Date:", endDate)

    if revenue and grossProfit:
        print("Gross Margin:", round(grossProfit / revenue * 100, 2), "%")

    if revenue and operatingIncome:
        print("Operating Margin:", round(operatingIncome / revenue * 100, 2), "%")

    if revenue and netIncome:
        print("Net Margin:", round(netIncome / revenue * 100, 2), "%")

    if netIncome and totalAssets:
        print("ROA:", round(netIncome / totalAssets * 100, 2), "%")

    if netIncome and equity:
        print("ROE:", round(netIncome / equity * 100, 2), "%")

    if totalLiabilities and equity:
        print("Debt/Equity:", round(totalLiabilities / equity, 2))

    print("_" * 50)

print("\nGROWTH VALUES")
print("_" * 50)

#dates = sorted(set(endDate for label, endDate in results), reverse=True)

growthDates = sorted(
    [endDate for label, endDate in results if label == "Revenue"],
    reverse=True
)


for i in range(len(growthDates) - 1):
    currentDate = growthDates[i]
    priorDate = growthDates[i + 1]

    currentRevenue = results.get(("Revenue", currentDate))
    priorRevenue = results.get(("Revenue", priorDate))

    currentEPS = results.get(("EPS Diluted", currentDate))
    priorEPS = results.get(("EPS Diluted", priorDate))

    print("Date:", currentDate, "vs", priorDate)

    if currentRevenue and priorRevenue:
        revenueGrowth = (currentRevenue - priorRevenue) / priorRevenue * 100
        print("Revenue Growth:", round(revenueGrowth, 2), "%")

    if currentEPS and priorEPS:
        epsGrowth = (currentEPS - priorEPS) / priorEPS * 100
        print("EPS Growth:", round(epsGrowth, 2), "%")

    print("_" * 50)

stockPrice = 298.01  # change this manually for now

print("\nVALUATION VALUES")
print("_" * 50)

latestDate = growthDates[0]

netIncome = results.get(("Net Income", latestDate))
operatingIncome = results.get(("Operating Income", latestDate))
cash = results.get(("Cash", latestDate))
debt = results.get(("Long Term Debt", latestDate))
equity = results.get(("Stockholders Equity", latestDate))
sharesOutstanding = results.get(("Shares Outstanding", latestDate))
epsDiluted = results.get(("EPS Diluted", latestDate))
incomeTaxExpense = results.get(("Income Tax Expense", latestDate))
preTaxIncome = results.get(("Pre Tax Income", latestDate))

# Shares Outstanding is in THOUSANDS, so multiply by 1,000
if sharesOutstanding:
    realSharesOutstanding = sharesOutstanding * 1_000
else:
    realSharesOutstanding = None

if realSharesOutstanding:
    marketCap = stockPrice * realSharesOutstanding
    print("Market Cap:", round(marketCap / 1_000_000_000, 2), "Billion")

if netIncome and realSharesOutstanding:
    earningsYield = netIncome * 1_000_000 / marketCap * 100
    print("Earnings Yield:", round(earningsYield, 2), "%")

if epsDiluted:
    peRatio = stockPrice / epsDiluted
    print("P/E Ratio:", round(peRatio, 2))

if realSharesOutstanding and debt and cash:
    enterpriseValue = marketCap + (debt * 1_000_000) - (cash * 1_000_000)
    print("Enterprise Value:", round(enterpriseValue / 1_000_000_000, 2), "Billion")

#if incomeTaxExpense and preTaxIncome:
    #taxRate = incomeTaxExpense / preTaxIncome
   # nopat = operatingIncome * (1 - taxRate)

   # print("Tax Rate:", round(taxRate * 100, 2), "%")
    #print("NOPAT:", round(nopat, 2), "Millions")

   # if debt and equity and cash:
       # investedCapital = debt + equity - cash
       # roic = nopat / investedCapital * 100
       # print("ROIC:", round(roic, 2), "%")

print("_" * 50)
#print(positionIncomeStatement)

#convert_PlainText = testParser.get_text()
#print(type(convert_PlainText))
#print(convert_PlainText[:5000])
#print(len(html_content))
#print(type(html_content))
#print (html_content[:1000])
