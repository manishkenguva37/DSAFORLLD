def CumlativeArray(GivenArr):
    print("From fron cumlative",GivenArr)
    ZerosArray= [0] * len(GivenArr)
    for i in range(len(GivenArr)):
        if(i==0):
            ZerosArray[i]  = GivenArr[i]
        else:
            ZerosArray[i] = GivenArr[i]+ZerosArray[i-1]
    

    print("sample array",ZerosArray)
    
    return ZerosArray




def prefixGet(GivenArr):
   print(GivenArr)
   SUMARRAY = [0] * len(GivenArr)
   print("sumarray",SUMARRAY)
   cumsumArray = CumlativeArray(GivenArr)
   UserAskeD = 3
   # first iteratiom
   print("CumSUM",cumsumArray[UserAskeD])
    
     



arr = [2,3,4,6,7]


prefixGet(arr)













