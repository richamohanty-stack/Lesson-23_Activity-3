SPCM_code={"India":'0091',
           "USA":'001',
           "UK":'0044',
           "Australia":'0061',
           "Canada":'001',
           "Germany":'0049',
           "France":'0033',
           "Italy":'0039',}

print("Country code for India: ")
print(SPCM_code.get("India", "Not Found"))

print("Country code for Japan: ")
print(SPCM_code.get("Japan", "Not Found"))