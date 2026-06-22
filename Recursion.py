
def bsearch(list,idx0,idxn,val):

    if(idxn<idx0):
        return None
    else:
        midval = idx0+((idxn-idx0)//2)

        if list[midval]>val:
            return bsearch(list,idx0,midval-1,val)
        elif list[midval]<val:
            return bsearch(list,midval+1,idxn,val)
    else:
        return midval

List = [1,2,54,3,5,21,6,7]
print(bsearch(list,0,5,24))
print(bsearch(list,0,5,21))